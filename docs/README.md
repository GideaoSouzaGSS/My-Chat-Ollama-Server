# 🤖 Chat com LLM Local — Ollama AI Chat

Interface premium e moderna para conversar com modelos de linguagem locais usando Ollama.

![Interface Preview](chat_interface_preview_1769969004403.png)

## Sumário
- [Características](#✨-características)
- [Instalação](#🚀-instalação)
- [Uso](#📖-uso)
- [Configuração](#🔧-configuração)
- [Solução de Problemas](#🐛-solução-de-problemas)
- [Contribuições](#🤝-contribuições)
- [Licença](#📄-licença)

## ✨ Características

- **Tema escuro vibrante** com glassmorphism e animações suaves
- **Chat em tempo real** com streaming de respostas
- **Histórico persistente (SQLite)** e múltiplos modelos Ollama
- **Suporte completo a Markdown** e syntax highlighting
- **Atalho global** para abrir/ocultar a janela (Ctrl + Numpad *)

## 🚀 Instalação

### Pré-requisitos
- Instale o Ollama: https://ollama.ai/download (Windows: execute o instalador)
- Baixe um modelo (exemplo):

```bash
ollama pull mistral
```

### Dependências Python (recomendado: virtualenv)
Crie e ative um virtualenv:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

Instale dependências:

```bash
pip install -r requirements.txt
# ou (alternativa)
pip install PyQt6 PyQt6-WebEngine requests markdown pynput
```

> Sugestão: posso criar um `requirements.txt` com as dependências listadas se desejar ✅

## 📖 Uso

### Executar o aplicativo
O ponto de entrada atual está em `src/my-chat.py`.

```bash
# Windows
python src\my-chat.py
# macOS / Linux
python src/my-chat.py
```

### Atalhos
- **Ctrl + Numpad***: Mostrar/ocultar janela
- **Enter**: Enviar mensagem
- **Esc**: Fechar (quando aplicável)

> Se o atalho global não funcionar no Windows, tente executar como administrador ou altere o atalho no código (veja [Configuração](#🔧-configuração)).

## 🔧 Configuração

Configurações centrais estão em `src/config.py`. Exemplos:

```python
# Host do Ollama
OLLAMA_HOST = "http://localhost:11434"

# Nível de opacidade da janela
OPACITY_LEVEL = 0.90
```

Para alterar o atalho global ou comportamento do listener, edite `src/my-chat.py` na função `start_hotkey_listener()`.

## 🐛 Solução de Problemas

- Ollama não conecta:
```bash
ollama list
ollama serve
```
- Erro de importação PyQt6:
```bash
pip install --upgrade PyQt6 PyQt6-WebEngine
```
- Atalho global não funciona: verifique conflitos com outras aplicações ou execute como administrador.

## 🤝 Contribuições

- Abra uma issue descrevendo o problema/feature
- Crie uma branch, implemente e envie um PR
- Inclua testes quando fizer sentido

## 📄 Licença
Projeto de código aberto — sinta-se livre para usar e modificar.

---

**Desenvolvido com ❤️ e IA**

*Aproveite sua experiência premium de chat com LLMs locais!* 🚀
