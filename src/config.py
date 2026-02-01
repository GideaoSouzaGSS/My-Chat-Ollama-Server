"""
Configurações centralizadas da aplicação
"""
import os
from pathlib import Path

# Diretórios
BASE_DIR = Path(__file__).parent
LOGS_DIR = BASE_DIR / "logs"
DATA_DIR = BASE_DIR / "data"

# Criar diretórios se não existirem
LOGS_DIR.mkdir(exist_ok=True)
DATA_DIR.mkdir(exist_ok=True)

# Ollama
OLLAMA_HOST = "http://localhost:11434"

# Database
DB_NAME = str(DATA_DIR / "chat_history.db")

# UI
OPACITY_LEVEL = 0.90
WINDOW_TITLE = "Ollama AI Chat"
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800

# Modo Compacto
COMPACT_WIDTH = 280  # Ultra-compacto (mínimo possível)
COMPACT_HEIGHT = 430
COMPACT_MAX_RESPONSE_LENGTH = 300  # Caracteres por fragmento

# Streaming (otimizado para JavaScript injection)
STREAM_UPDATE_MS = 50        # Atualiza a cada 50ms (~20 FPS)
STREAM_DEBOUNCE_MS = 150     # [DEPRECATED] Mantido para compatibilidade
STREAM_BATCH_SIZE = 50       # [DEPRECATED] Mantido para compatibilidade

# Logging
LOG_LEVEL = "DEBUG"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_FILE = str(LOGS_DIR / "app.log")

# Prompt do Modo Compacto
COMPACT_MODE_PROMPT = """MODO COMPACTO

Você está em modo de respostas ultra-concisas para consultas rápidas.

REGRAS OBRIGATÓRIAS:
1. 🔹 MÁXIMO 300 CARACTERES por resposta
2. 🔹 Se precisar mais, PARE e diga "continuar?" 
3. 🔹 Sem introduções ou conclusões
4. 🔹 Direto ao ponto essencial
5. 🔹 Use bullets quando possível

Exemplo:
❌ "O padrão Repository é uma abstração que encapsula a lógica de acesso a dados..."
✅ "Repository: camada entre domínio e dados. Isola queries. Facilita testes."

IMPORTANTE: Se resposta > 300 chars, fragmente em tópicos separados.
"""

# Prompt do Modo Senior (mantido para compatibilidade)
SENIOR_MODE_PROMPT = """MODO SENIOR

Você está falando com um engenheiro de software sênior. 
Regras de resposta:

1. 🔹 **MÍNIMO NECESSÁRIO** - Sem explicações básicas, analogias ou didatismo
2. 🔹 **DIRETO AO PONTO** - Respostas concisas, técnicas e densas
3. 🔹 **ASSUMA CONHECIMENTO** - De arquitetura, padrões e boas práticas
4. 🔹 **EXTENSÃO SOB DEMANDA** - Apenas detalhe se explicitamente solicitado
5. 🔹 **FOCALIZADO** - No problema específico da pergunta

Exemplo de resposta ideal:
❌ "O CQRS é um padrão que separa operações de leitura e escrita..."
✅ "CQRS: Commands (Write) → Event Store; Queries (Read) → Projections"

Modo padrão: respostas de 1-3 bullets ou 1-2 frases.
Extensão apenas quando pedir "detalhe", "explique mais" ou similar.

Todo codigo gerado deve ser completo.

Especificações do sistema:
- RTX 5060TI 16GB VRAM
- I9 11900
- 32GB RAM 3200MHz
- Windows 11 PRO
"""
