# 🚀 Ollama AI Chat Server - Desktop Client

Uma interface desktop premium, leve e poderosa para interagir com modelos de linguagem locais via **Ollama**. Desenvolvida com foco em produtividade, minimalismo e performance.

![Versão](https://img.shields.io/badge/versão-1.0.0-blueviolet)
![Python](https://img.shields.io/badge/Python-3.10+-blue)
![PyQt6](https://img.shields.io/badge/Framework-PyQt6-green)
![Ollama](https://img.shields.io/badge/AI-Ollama-white)

---

## 🌟 Destaques

- **Interface Premium**: Design moderno com transparência (glassmorphism), modo escuro nativo e ícones profissionais.
- **Modos Especializados**:
  - **Modo Senior**: Respostas densas, técnicas e diretas, otimizadas para engenheiros de software experientes.
  - **Modo Compacto**: Uma janela ultra-reduzida (`280x430`) para consultas rápidas sem ocupar espaço na tela, com fragmentação inteligente de respostas longas.
- **Produtividade Máxima**:
  - **Hotkey Global**: `Ctrl + *` (Numpad) para mostrar/ocultar a janela instantaneamente de qualquer lugar do sistema.
  - **System Tray**: Integração total com a bandeja do sistema para acesso rápido e execução em segundo plano.
- **Arquitetura Robusta**: Implementado seguindo padrões **MVC**, **Service Layer** e **Repository Pattern** para máxima manutenibilidade.

---

## 🛠️ Tecnologias

- **Linguagem:** Python 3.10+
- **Interface Gráfica:** PyQt6 (com QWebEngine para renderização de Chat)
- **Estilização:** CSS customizado para PyQt (estilo moderno/escuro)
- **Banco de Dados:** SQLite (persistência de histórico)
- **Comunicação AI:** Ollama API (Streaming em tempo real)
- **Ícones:** FontAwesome (via QtAwesome)

---

## 🚀 Como Iniciar

### Pré-requisitos

1. **Ollama**: Certifique-se de que o [Ollama](https://ollama.ai/) está instalado e rodando em `http://localhost:11434`.
2. **Modelos**: Baixe os modelos que deseja usar (ex: `ollama run llama3`, `ollama run qwen2.5-coder`).

### Instalação

1. Clone o repositório:
   ```bash
   git clone https://github.com/GideaoSouzaGSS/My-Chat-Ollama-Server.git
   cd My-Chat-Ollama-Server
   ```

2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
   *(Nota: Caso o arquivo requirements.txt não exista, instale manualmente: `pip install PyQt6 PyQt6-WebEngine qtawesome pynput requests markdown pygments`)*

3. Inicie a aplicação:
   ```bash
   python src/app.py
   ```

---

## ⌨️ Atalhos e Comandos

| Atalho | Ação |
| :--- | :--- |
| `Ctrl + *` (Numpad) | Mostrar / Ocultar a janela (Global) |
| `Enter` | Enviar mensagem |
| `Botão Compacto` | Alterna para interface mini lateral |
| `Botão Senior` | Ativa o modo de respostas de alto nível técnico |

---

## 📂 Estrutura do Projeto

```text
src/
├── app.py              # Ponto de entrada e Janela Principal (View/Controller)
├── ollama_service.py   # Camada de integração com a API do Ollama
├── database.py         # Camada de persistência (Repository Pattern)
├── chat_renderer.py    # Lógica de renderização HTML/JS do chat
├── styles.py           # Definições de estilos CSS (PyQt)
├── config.py           # Configurações globais e prompts de sistema
├── text_utils.py       # Utilitários para processamento de texto e fragmentação
└── logger.py           # Configuração de logs do sistema
```

---

## ⚙️ Configuração (config.py)

Você pode ajustar o comportamento da aplicação diretamente no arquivo `src/config.py`:

- `OPACITY_LEVEL`: Opacidade da janela (padrão: 0.90).
- `COMPACT_WIDTH/HEIGHT`: Dimensões do modo compacto.
- `OLLAMA_HOST`: Endereço da API do Ollama.
- `COMPACT_MODE_PROMPT`: O "System Prompt" que define o comportamento conciso.

---

## 📝 Notas de Versão

### v1.0.0
- Lançamento inicial com interface PyQt6 completa.
- Implementação dos modos Compacto e Senior.
- Suporte a streaming de texto original do Ollama.
- Persistência de conversas com títulos automáticos.
- Hotkey global e System Tray.

---

Desenvolvido com ❤️ para a comunidade Local AI.
