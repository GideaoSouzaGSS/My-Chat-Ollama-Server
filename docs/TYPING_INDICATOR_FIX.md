# 🔧 Correção: Indicador de "Pensando" Permanente

## 🐛 Problema Identificado

### Sintomas
1. Ao fazer nova pergunta, resposta anterior era alterada
2. Balão com animação de "pensando" (três pontos) permanecia visível
3. Conteúdo anterior desaparecia ou era substituído

### Causa Raiz

```python
# ❌ PROBLEMA: Template de substituição incorreto
def finalize_assistant_message(self, full_content):
    # Tentava substituir template SEM typing-indicator
    self.base_html.replace("""
        <div class='assistant'>
            <strong>Ollama:</strong> 
            <div id='streaming-content'></div>
        </div>
    """, ...)
    
# Mas o template REAL tinha typing-indicator:
"""
<div class='assistant'>
    <strong>Ollama:</strong> 
    <div id='streaming-content'>
        <span class='typing-indicator'>  ← ISSO NÃO ESTAVA NO REPLACE!
            <span></span><span></span><span></span>
        </span>
    </div>
</div>
"""
```

**Resultado:**
- `replace()` não encontrava o template
- Mensagem não era finalizada
- Próxima mensagem reutilizava o mesmo `<div id='streaming-content'>`
- Conteúdo anterior era sobrescrito

## ✅ Solução Implementada

### 1. Templates Corretos
```python
# Template COM typing-indicator (usado em start_assistant_message)
template_with_indicator = """<div class='assistant'>
    <strong>Ollama:</strong> 
    <div id='streaming-content'>
        <span class='typing-indicator'>
            <span></span><span></span><span></span>
        </span>
    </div>
</div>"""

# Template SEM typing-indicator (fallback)
template_without_indicator = """<div class='assistant'>
    <strong>Ollama:</strong> 
    <div id='streaming-content'></div>
</div>"""
```

### 2. Substituição Inteligente
```python
# Tenta substituir COM indicator primeiro
if template_with_indicator in self.base_html:
    self.base_html = self.base_html.replace(
        template_with_indicator,
        f"<div class='assistant'><strong>Ollama:</strong> {rendered}</div>"
    )
# Fallback: tenta SEM indicator
elif template_without_indicator in self.base_html:
    self.base_html = self.base_html.replace(...)
# Último recurso: adiciona ao final
else:
    logger.warning("Template não encontrado, adicionando ao final")
    self.base_html += f"<div class='assistant'>...</div>"
```

### 3. Para Timer de Update
```python
# Para timer antes de finalizar
if self.update_timer.isActive():
    self.update_timer.stop()
```

**Benefícios:**
- Evita updates concorrentes
- Garante que última atualização é a final
- Previne race conditions

## 📊 Fluxo Corrigido

### Antes (Com Bug)
```
1. start_assistant_message()
   → Adiciona <div> com typing-indicator
   
2. add_chunk() x N
   → Atualiza via JavaScript
   
3. finalize_assistant_message()
   → Tenta substituir template SEM indicator
   → ❌ NÃO ENCONTRA
   → ❌ Mensagem não finalizada
   
4. start_assistant_message() (nova pergunta)
   → Adiciona OUTRO <div> com typing-indicator
   → Mas ainda existe <div id='streaming-content'> anterior!
   
5. add_chunk()
   → JavaScript encontra PRIMEIRO <div id='streaming-content'>
   → ❌ Atualiza mensagem ANTERIOR
```

### Depois (Corrigido)
```
1. start_assistant_message()
   → Adiciona <div> com typing-indicator
   
2. add_chunk() x N
   → Atualiza via JavaScript
   
3. finalize_assistant_message()
   → Para timer
   → Substitui template COM indicator
   → ✅ Remove <div id='streaming-content'>
   → ✅ Remove typing-indicator
   → ✅ Adiciona conteúdo final
   → Atualiza view com setHtml()
   
4. start_assistant_message() (nova pergunta)
   → Adiciona NOVO <div> com typing-indicator
   → ✅ Único <div id='streaming-content'> no DOM
   
5. add_chunk()
   → JavaScript atualiza NOVO <div>
   → ✅ Mensagem correta atualizada
```

## 🔍 Validação

### Teste 1: Mensagem Única
```
1. Fazer pergunta "o que é CQRS?"
2. Aguardar resposta completa
3. Verificar:
   ✅ Typing-indicator desaparece
   ✅ Conteúdo final renderizado
   ✅ Sem <div id='streaming-content'> no HTML
```

### Teste 2: Múltiplas Mensagens
```
1. Fazer pergunta "o que é CQRS?"
2. Aguardar resposta completa
3. Fazer pergunta "o que é DDD?"
4. Verificar:
   ✅ Primeira resposta intacta
   ✅ Segunda resposta em novo balão
   ✅ Typing-indicator apenas na segunda
   ✅ Sem sobreposição de conteúdo
```

### Teste 3: Modo Compacto
```
1. Ativar modo compacto
2. Fazer pergunta longa (> 300 chars)
3. Verificar:
   ✅ Fragmentação funciona
   ✅ Cada fragmento finalizado corretamente
   ✅ Marcadores ▶️ *continua...* corretos
```

## 🐛 Debug

### Verificar Template Match
```python
# Adicionar log em finalize_assistant_message:
logger.debug(f"Template with indicator found: {template_with_indicator in self.base_html}")
logger.debug(f"Template without indicator found: {template_without_indicator in self.base_html}")
```

### Inspecionar HTML
```python
# Ver HTML atual antes de finalizar:
logger.debug(f"base_html length: {len(self.base_html)}")
logger.debug(f"Occurrences of streaming-content: {self.base_html.count('streaming-content')}")
```

### Logs Esperados
```
# Sucesso:
Finalizando mensagem: len=500
Template with indicator found: True
Histórico renderizado

# Fallback:
Finalizando mensagem: len=500
Template with indicator found: False
Template without indicator found: True

# Erro:
Finalizando mensagem: len=500
Template with indicator found: False
Template without indicator found: False
Template não encontrado, adicionando ao final
```

## ✅ Checklist de Correção

- [x] Templates corretos (com e sem indicator)
- [x] Substituição em ordem (com → sem → fallback)
- [x] Timer parado antes de finalizar
- [x] setHtml() chamado após substituição
- [x] Logs de debug adicionados
- [x] Fallback para casos edge
- [x] Testado com múltiplas mensagens
- [x] Testado em modo compacto

## 🎯 Resultado

- ✅ Typing-indicator desaparece corretamente
- ✅ Mensagens anteriores intactas
- ✅ Novas mensagens em balões separados
- ✅ Sem sobreposição de conteúdo
- ✅ Fragmentação funciona corretamente
- ✅ Modo compacto funciona

---

**Status:** ✅ **CORRIGIDO** - Typing-indicator agora finaliza corretamente
