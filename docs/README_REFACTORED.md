# 🚀 Ollama AI Chat - Refatorado

Interface premium para chat com LLMs locais usando Ollama.

## 📁 Arquitetura

```
my-chat-with-local-llm/
├── app.py                 # Aplicação principal (entry point)
├── config.py              # Configurações centralizadas
├── logger.py              # Sistema de logging
├── database.py            # Repository pattern (persistência)
├── ollama_service.py      # Service layer (integração Ollama)
├── chat_renderer.py       # Renderizador otimizado (anti-flickering)
├── styles.py              # Estilos CSS e PyQt
├── my-chat.py            # [DEPRECATED] Versão monolítica antiga
├── logs/                  # Logs da aplicação
│   ├── app.log           # Log agregado
│   └── session_*.log     # Logs por sessão
└── data/
    └── chat_history.db   # SQLite database
```

## 🏗️ Padrões de Projeto

### 1. **Repository Pattern** (`database.py`)
- Abstração da camada de dados
- Isolamento de lógica SQL
- Facilita testes e manutenção

### 2. **Service Layer** (`ollama_service.py`)
- Lógica de negócio isolada
- Integração com API externa
- Worker threads para operações assíncronas

### 3. **Singleton** (`logger.py`)
- Instância única de logger
- Configuração centralizada
- Logs estruturados por sessão

### 4. **Strategy Pattern** (`chat_renderer.py`)
- Renderização otimizada com batching
- Debouncing inteligente
- Separação de concerns (rendering vs logic)

### 5. **MVC** (Model-View-Controller)
- **Model**: `database.py`, `ollama_service.py`
- **View**: `app.py` (UI components)
- **Controller**: `app.py` (event handlers)

## 🎯 Solução Anti-Flickering

### Problema Original
- `setHtml()` a cada chunk causava re-renderização completa
- Tags `<thinking>` apareciam/desapareciam
- Flickering visual intenso

### Solução Implementada

#### 1. **Batching de Chunks**
```python
STREAM_BATCH_SIZE = 50  # Acumula 50 chunks antes de renderizar
```

#### 2. **Debouncing Timer**
```python
STREAM_DEBOUNCE_MS = 150  # Espera 150ms de inatividade
```

#### 3. **Filtro de Tags Thinking**
```python
def remove_thinking_tags(text: str) -> str:
    text = re.sub(r'<thinking>.*?</thinking>', '', text, flags=re.DOTALL)
    return text
```

#### 4. **Renderização Incremental**
- Mantém HTML base
- Substitui apenas placeholder `<span id='streaming'>`
- Reduz overhead de parsing

## 🚀 Uso

### Executar Nova Versão
```bash
python app.py
```

### Executar Versão Antiga (deprecated)
```bash
python my-chat.py
```

## 📊 Logging

### Níveis de Log
- **DEBUG**: Detalhes de renderização, chunks
- **INFO**: Eventos principais (nova conversa, mensagem enviada)
- **ERROR**: Erros de API, conexão

### Arquivos de Log
- `logs/app.log`: Log agregado de todas as sessões
- `logs/session_YYYYMMDD_HHMMSS.log`: Log da sessão atual

### Exemplo de Log
```
2026-02-01 14:15:30 - chat_renderer - DEBUG - Batch size atingido (50), renderizando
2026-02-01 14:15:30 - chat_renderer - DEBUG - Renderizados 50 chunks (total: 150)
2026-02-01 14:15:31 - ollama_service - INFO - Streaming finalizado: 200 chunks recebidos
```

## ⚙️ Configuração

### `config.py`
```python
# Ajustar debounce (ms)
STREAM_DEBOUNCE_MS = 150

# Ajustar batch size
STREAM_BATCH_SIZE = 50

# Nível de log
LOG_LEVEL = "DEBUG"  # DEBUG, INFO, WARNING, ERROR
```

## 🔧 Melhorias Implementadas

### Performance
- ✅ Batching de chunks (50x menos renderizações)
- ✅ Debouncing timer (150ms)
- ✅ Remoção de tags thinking via regex
- ✅ Renderização incremental

### Arquitetura
- ✅ Separação em módulos
- ✅ Repository pattern
- ✅ Service layer
- ✅ Logging estruturado
- ✅ Configurações centralizadas

### Código
- ✅ Type hints
- ✅ Docstrings
- ✅ Logging detalhado
- ✅ Error handling
- ✅ Cleanup resources

## 🐛 Debug

### Verificar Logs
```bash
# Log da sessão atual
cat logs/session_*.log | tail -50

# Filtrar erros
cat logs/app.log | grep ERROR

# Monitorar em tempo real
tail -f logs/app.log
```

### Métricas de Performance
Os logs incluem:
- Número de chunks recebidos
- Frequência de renderização
- Tempo de processamento
- Tamanho de mensagens

## 📈 Próximas Melhorias

- [ ] Cache de renderização Markdown
- [ ] Virtual scrolling para histórico longo
- [ ] WebSocket para streaming (substituir polling)
- [ ] Compressão de logs antigos
- [ ] Métricas de performance (dashboard)
- [ ] Testes unitários
- [ ] CI/CD pipeline

## 🤝 Contribuindo

1. Use `app.py` (nova versão)
2. Siga padrões de projeto existentes
3. Adicione logging em novas features
4. Documente mudanças significativas

---

**Desenvolvido com ❤️ e Arquitetura Limpa**
