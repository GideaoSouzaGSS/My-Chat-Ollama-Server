# 📦 Modo Compacto - Guia Completo

## 🎯 O Que É

Modo otimizado para consultas rápidas enquanto trabalha em outras aplicações. Combina:
- **Interface minimalista** (400x600px)
- **Respostas ultra-concisas** (máx 300 caracteres)
- **Fragmentação automática** de respostas longas

## 🔧 Como Funciona

### Ativação
1. Clique no botão **📦 Compacto** no header
2. Botão fica **azul ciano** quando ativado
3. Janela redimensiona automaticamente

### Comportamento

#### Interface
- **Ativado**: Janela 400x600px (compacta)
- **Desativado**: Janela 1200x800px (normal)
- Redimensionamento automático ao toggle

#### Respostas
- **Limite**: 300 caracteres por fragmento
- **Fragmentação**: Automática se resposta > 300 chars
- **Marcadores**: `▶️ *continua...*` entre fragmentos

## 📝 Prompt Injetado

```
MODO COMPACTO

Você está em modo de respostas ultra-concisas para consultas rápidas.

REGRAS OBRIGATÓRIAS:
1. 🔹 MÁXIMO 300 CARACTERES por resposta
2. 🔹 Se precisar mais, PARE e diga "continuar?" 
3. 🔹 Sem introduções ou conclusões
4. 🔹 Direto ao ponto essencial
5. 🔹 Use bullets quando possível

Exemplo:
❌ "O padrão Repository é uma abstração que encapsula..."
✅ "Repository: camada entre domínio e dados. Isola queries. Facilita testes."

IMPORTANTE: Se resposta > 300 chars, fragmente em tópicos separados.
```

## 💡 Fragmentação Automática

### Como Funciona

```python
# Resposta longa (800 caracteres)
"Repository é um padrão que abstrai acesso a dados. 
Benefícios: isolamento, testabilidade, manutenção. 
Implementação: interface + classe concreta. 
Exemplo: UserRepository com métodos CRUD..."

# Fragmentado automaticamente em 3 partes:
```

**Fragmento 1:**
```
Repository é um padrão que abstrai acesso a dados. 
Benefícios: isolamento, testabilidade, manutenção.

▶️ *continua...*
```

**Fragmento 2:**
```
Implementação: interface + classe concreta. 
Métodos típicos: GetById, GetAll, Add, Update, Delete.

▶️ *continua...*
```

**Fragmento 3:**
```
Exemplo: UserRepository com métodos CRUD.
Vantagens: troca de ORM sem afetar domínio.
```

### Lógica de Quebra

1. **Prioridade 1**: Quebra por parágrafos (`\n\n`)
2. **Prioridade 2**: Quebra por frases (`.`, `!`, `?`)
3. **Prioridade 3**: Quebra por palavras (espaços)

### Marcadores
- `▶️ *continua...*` - Há mais fragmentos
- Sem marcador - Último fragmento

## 🎯 Casos de Uso

### ✅ Ideal Para
- Consultas rápidas durante coding
- Debugging de erros específicos
- Verificação de sintaxe
- Lembretes de conceitos
- Comandos git/terminal
- Snippets de código

### ❌ Não Recomendado Para
- Tutoriais longos
- Explicações detalhadas
- Arquitetura de sistemas
- Código completo de features
- Documentação extensa

## 📊 Comparação de Modos

| Aspecto | Normal | Compacto |
|---------|--------|----------|
| **Janela** | 1200x800 | 400x600 |
| **Resposta** | Ilimitada | 300 chars |
| **Fragmentação** | Não | Sim (automática) |
| **Estilo** | Didático | Telegráfico |
| **Uso** | Aprendizado | Consulta rápida |

## 💻 Exemplos

### Exemplo 1: Consulta Rápida

**Pergunta:** "git rebase vs merge"

**Modo Normal:**
```
Git Rebase vs Merge

Ambos integram mudanças de branches, mas de formas diferentes:

MERGE:
- Cria commit de merge
- Preserva histórico completo
- Mais seguro para branches públicos
- Histórico pode ficar confuso

REBASE:
- Reaplica commits em cima da branch
- Histórico linear e limpo
- Reescreve histórico (perigoso em branches públicos)
- Melhor para branches locais

Quando usar cada um:
[... mais 500 caracteres ...]
```

**Modo Compacto:**

*Fragmento 1:*
```
Merge: cria commit de merge, preserva histórico.
Rebase: reaplica commits, histórico linear.

▶️ *continua...*
```

*Fragmento 2:*
```
Use merge: branches públicos, trabalho em equipe.
Use rebase: branches locais, limpar histórico antes de PR.

▶️ *continua...*
```

*Fragmento 3:*
```
Regra: nunca rebase em branch público/compartilhado.
```

### Exemplo 2: Erro Específico

**Pergunta:** "NullReferenceException em C#"

**Modo Compacto:**
```
NullReferenceException: tentou acessar membro de objeto null.

Causas comuns:
• Variável não inicializada
• Retorno null de método
• Array/lista vazia

Fix: use ?. (null-conditional) ou ?? (null-coalescing)
```

### Exemplo 3: Snippet de Código

**Pergunta:** "async/await C# exemplo"

**Modo Compacto:**

*Fragmento 1:*
```csharp
public async Task<string> GetDataAsync()
{
    var client = new HttpClient();
    var response = await client.GetAsync(url);
    
▶️ *continua...*
```

*Fragmento 2:*
```csharp
    return await response.Content.ReadAsStringAsync();
}

// Uso:
var data = await GetDataAsync();
```

## 🔍 Verificação

### Visual
- **Botão azul ciano** = Ativado
- **Botão cinza** = Desativado
- **Janela pequena** = Modo ativo
- **Janela grande** = Modo inativo

### Logs
```bash
tail -f logs/app.log | grep Compacto

# Saída ao ativar:
Modo Compacto: ATIVADO
Janela redimensionada: 400x600
Injetando prompt Compacto na conversa atual
Prompt Compacto injetado com sucesso

# Saída ao fragmentar:
Resposta fragmentada em 3 partes
```

### Database
```sql
-- Ver fragmentos salvos
SELECT role, substr(content, 1, 100), length(content)
FROM messages
WHERE chat_id = <ID>
ORDER BY timestamp;

-- Fragmentos terão:
-- length(content) <= 350 (300 + marcador)
-- Múltiplas mensagens 'assistant' consecutivas
```

## 🎨 Interface Compacta

### Layout Otimizado
```
┌─────────────────────────┐
│ 📦 Compacto [ON]    [−] │ ← Header compacto
├─────────────────────────┤
│                         │
│   💬 Chat View          │
│   (scrollable)          │
│                         │
│                         │
│                         │
├─────────────────────────┤
│ [Input]          [Send] │ ← Input fixo
└─────────────────────────┘
   400px x 600px
```

### Elementos Ocultos (Modo Compacto)
- Sidebar de conversas (opcional)
- Progress bar detalhada
- Informações extras

## 🔧 Configuração

### Ajustar Tamanho da Janela
```python
# config.py
COMPACT_WIDTH = 400   # Largura em pixels
COMPACT_HEIGHT = 600  # Altura em pixels
```

### Ajustar Tamanho dos Fragmentos
```python
# config.py
COMPACT_MAX_RESPONSE_LENGTH = 300  # Caracteres por fragmento

# Mais curto (tweets)
COMPACT_MAX_RESPONSE_LENGTH = 140

# Mais longo (parágrafos)
COMPACT_MAX_RESPONSE_LENGTH = 500
```

### Desabilitar Fragmentação
```python
# app.py, linha ~412
if self.compact_mode and False:  # ← Adicionar 'and False'
    # Fragmentação desabilitada
```

## 🐛 Troubleshooting

### Problema: Janela não redimensiona

**Causa:** Gerenciador de janelas bloqueando

**Solução:**
```python
# Adicionar em _toggle_compact_mode:
self.setMinimumSize(COMPACT_WIDTH, COMPACT_HEIGHT)
self.setMaximumSize(COMPACT_WIDTH, COMPACT_HEIGHT)
```

### Problema: Fragmentos muito pequenos

**Solução:** Aumentar `COMPACT_MAX_RESPONSE_LENGTH`
```python
COMPACT_MAX_RESPONSE_LENGTH = 500  # Era 300
```

### Problema: Resposta não fragmenta

**Verificar:**
1. Modo Compacto está ativado? (botão azul)
2. Resposta tem > 300 caracteres?
3. Logs mostram "Resposta fragmentada"?

**Debug:**
```python
# Adicionar log em _handle_finished:
logger.debug(f"Resposta: {len(cleaned_content)} chars")
logger.debug(f"Modo Compacto: {self.compact_mode}")
```

## ✅ Checklist de Uso

- [ ] Botão Compacto ativado (azul ciano)
- [ ] Janela redimensionada (400x600)
- [ ] Pergunta curta e específica
- [ ] Resposta fragmentada (se > 300 chars)
- [ ] Marcadores `▶️ *continua...*` visíveis

## 🎯 Dicas

### 1. Perguntas Diretas
```
✅ "git stash comando"
✅ "async/await C#"
✅ "SOLID princípios"
❌ "Explique arquitetura de microserviços"
```

### 2. Use Comandos
```
"lista"
"exemplo"
"sintaxe"
"diferença X vs Y"
```

### 3. Combine com Modo Always-on-Top
- Janela fica sobre outras aplicações
- Consulta rápida sem alt-tab
- Ideal para debugging

### 4. Atalho Rápido
- **Ctrl + *** - Mostrar/ocultar
- Consulta sem tirar mãos do teclado

---

**Modo Compacto:** Respostas rápidas, interface mínima, máxima produtividade! 🚀
