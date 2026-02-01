# 👨‍💻 Modo Senior - Guia de Uso

## 🎯 O Que É

Modo que configura o LLM para dar respostas técnicas, concisas e diretas, assumindo que você é um engenheiro de software sênior.

## 🔧 Como Funciona

### Ativação
1. Clique no botão **👨‍💻 Senior** no header
2. Botão fica **rosa** quando ativado
3. Botão fica **cinza** quando desativado

### Comportamento

#### Em Nova Conversa
- Prompt system é injetado automaticamente
- Todas as mensagens seguem o modo Senior

#### Em Conversa Existente
- Ao ativar, prompt é injetado **imediatamente**
- Próximas mensagens seguem o modo Senior
- Mensagens anteriores não são afetadas

## 📝 Prompt Injetado

```
MODO SENIOR

Você está falando com um engenheiro de software sênior. 
Regras de resposta:

1. 🔹 MÍNIMO NECESSÁRIO - Sem explicações básicas
2. 🔹 DIRETO AO PONTO - Respostas concisas e técnicas
3. 🔹 ASSUMA CONHECIMENTO - De arquitetura e padrões
4. 🔹 EXTENSÃO SOB DEMANDA - Detalhe apenas se solicitado
5. 🔹 FOCALIZADO - No problema específico

Exemplo:
❌ "O CQRS é um padrão que separa operações..."
✅ "CQRS: Commands (Write) → Event Store; Queries (Read) → Projections"

Modo padrão: 1-3 bullets ou 1-2 frases.
Todo código gerado deve ser completo.

Specs: RTX 5060TI 16GB, I9 11900, 32GB RAM, Win11 PRO
```

## 💡 Exemplos de Uso

### ❌ Sem Modo Senior
**Pergunta:** "O que é CQRS?"

**Resposta:**
```
CQRS é um acrônimo em inglês para Command Query Responsibility 
Segregation, que em português pode ser traduzido como Separação 
de Responsabilidades entre Comando e Consulta.

É um padrão de arquitetura de software que consiste em separar 
a lógica para ler dados (Query) da lógica para escrever ou alterar 
dados (Command).

Aqui está uma explicação detalhada de como funciona e por que é usado:

1. A Separação (Comando vs. Consulta)
   - Comandos (Commands): São operações que modificam o estado...
   - Consultas (Queries): São operações que apenas leem dados...

[... 10+ parágrafos ...]
```

### ✅ Com Modo Senior
**Pergunta:** "O que é CQRS?"

**Resposta:**
```
CQRS

(pronunciado C-que-R-C-S) é a sigla em inglês para 
COMMAND QUERY RESPONSIBILITY SEGREGATION

Em termos simples,
CQRS É UM PADRÃO DE ARQUITETURA QUE SEPARA AS OPERAÇÕES DE 
ESCRITA (COMANDOS) DAS OPERAÇÕES DE LEITURA (CONSULTAS).

Aqui está uma explicação detalhada de como funciona e por que é usado:

1. A Diferença entre Comando e Consulta
```

## 🔍 Verificação

### Como Saber se Está Ativo

#### Visual
- Botão **rosa/gradiente** = Ativado
- Botão **cinza** = Desativado

#### Logs
```bash
# Ver logs
tail -f logs/app.log | grep "Modo Senior"

# Saída quando ativar:
2026-02-01 14:30:00 - __main__ - INFO - Modo Senior: ATIVADO
2026-02-01 14:30:00 - __main__ - INFO - Injetando prompt Senior na conversa atual
2026-02-01 14:30:00 - __main__ - DEBUG - Prompt Senior injetado com sucesso
```

#### Database
```sql
-- Verificar se prompt foi injetado
SELECT role, substr(content, 1, 50) 
FROM messages 
WHERE chat_id = <ID> 
ORDER BY timestamp;

-- Deve ter uma linha:
-- role='system', content='MODO SENIOR\n\nVocê está falando...'
```

## 🎯 Casos de Uso

### ✅ Quando Usar
- Debugging rápido
- Revisão de código
- Arquitetura de sistemas
- Padrões de projeto
- Performance optimization
- Questões técnicas específicas

### ❌ Quando NÃO Usar
- Aprendizado de conceitos novos
- Explicações didáticas
- Tutoriais passo-a-passo
- Documentação detalhada

## 🔧 Troubleshooting

### Problema: Respostas ainda muito longas

**Solução 1:** Seja mais específico
```
❌ "Como funciona autenticação?"
✅ "JWT vs Session: trade-offs de performance"
```

**Solução 2:** Peça formato específico
```
"Liste em bullets os 3 principais problemas de N+1 queries"
```

**Solução 3:** Use comandos diretos
```
"Código apenas, sem explicação"
"Resumo em 1 frase"
"Apenas a resposta"
```

### Problema: Modo não está funcionando

**Verificar:**
1. Botão está rosa?
2. Logs mostram "Prompt Senior injetado"?
3. Criou nova mensagem após ativar?

**Solução:**
1. Desativar e reativar o modo
2. Criar nova conversa com modo ativado
3. Verificar logs para erros

### Problema: Prompt não foi injetado

**Causa:** Conversa já tinha mensagem system

**Solução:**
- Criar nova conversa
- Ou: Limpar database e reiniciar

## 📊 Comparação de Respostas

| Aspecto | Normal | Senior |
|---------|--------|--------|
| **Tamanho** | 500-1000 palavras | 50-200 palavras |
| **Estilo** | Didático | Técnico |
| **Exemplos** | Muitos | Mínimos |
| **Código** | Comentado | Direto |
| **Analogias** | Sim | Não |

## 🎓 Dicas

### 1. Combine com perguntas específicas
```
✅ "Redis vs Memcached: latência em cenário de 10k req/s"
❌ "Qual cache usar?"
```

### 2. Peça formatos estruturados
```
"Liste em bullets"
"Tabela comparativa"
"Apenas código"
"Diagrama ASCII"
```

### 3. Use para revisão de código
```
"Code review deste handler: [código]"
"Vulnerabilidades neste SQL: [query]"
"Otimizações possíveis: [função]"
```

### 4. Debugging rápido
```
"Por que este N+1: [código ORM]"
"Memory leak aqui: [código]"
"Race condition em: [código]"
```

## ✅ Checklist de Uso

- [ ] Botão Senior ativado (rosa)
- [ ] Nova mensagem enviada após ativar
- [ ] Pergunta específica e técnica
- [ ] Logs confirmam injeção do prompt
- [ ] Resposta concisa recebida

---

**Modo Senior:** Respostas técnicas, diretas e sem enrolação! 🚀
