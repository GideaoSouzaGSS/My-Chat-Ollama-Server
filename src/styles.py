"""
Estilos CSS para a aplicação - Dark Premium Theme
Cor de destaque: #d0d0d0 (cinza suave)
"""

MARKDOWN_CSS = """
<style>
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }
    
    body {
        background: #0a0a0a;
        color: #e0e0e0;
        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Inter', sans-serif;
        font-size: 14px;
        line-height: 1.6;
        padding: 20px;
        -webkit-font-smoothing: antialiased;
    }
    
    /* Mensagens */
    .user, .assistant {
        padding: 16px 20px;
        margin: 12px 0;
        border-radius: 10px;
        border-left: 3px solid transparent;
    }
    
    .user {
        background: #111111;
        border-left-color: #d0d0d0;
    }
    
    .assistant {
        background: #0f0f0f;
        border-left-color: #666666;
    }
    
    strong {
        color: #d0d0d0;
        font-weight: 600;
        font-size: 13px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    /* Tipografia */
    p {
        margin: 10px 0;
        color: #cccccc;
    }
    
    h1, h2, h3, h4, h5, h6 {
        color: #d0d0d0;
        margin: 16px 0 10px 0;
        font-weight: 600;
        line-height: 1.3;
    }
    
    h1 { font-size: 20px; }
    h2 { font-size: 18px; }
    h3 { font-size: 16px; }
    
    /* Links */
    a {
        color: #d0d0d0;
        text-decoration: none;
        border-bottom: 1px solid #666666;
    }
    
    a:hover {
        border-bottom-color: #d0d0d0;
    }
    
    /* Listas */
    ul, ol {
        margin: 10px 0;
        padding-left: 30px;
        color: #cccccc;
    }
    
    li {
        margin: 6px 0;
    }
    
    /* Código */
    code {
        background: #0a0a0a;
        color: #d0d0d0;
        padding: 3px 6px;
        border-radius: 4px;
        font-family: 'JetBrains Mono', 'Fira Code', 'Consolas', monospace;
        font-size: 13px;
        border: 1px solid #1a1a1a;
    }
    
    pre {
        background: #0a0a0a;
        border: 1px solid #1a1a1a;
        border-radius: 8px;
        padding: 16px;
        margin: 12px 0;
        overflow-x: auto;
    }
    
    pre code {
        background: transparent;
        border: none;
        padding: 0;
        color: #e0e0e0;
    }
    
    /* Blockquotes */
    blockquote {
        border-left: 3px solid #333333;
        padding-left: 16px;
        margin: 12px 0;
        color: #999999;
        font-style: italic;
    }
    
    /* Tabelas */
    table {
        border-collapse: collapse;
        width: 100%;
        margin: 12px 0;
    }
    
    th, td {
        border: 1px solid #1a1a1a;
        padding: 10px;
        text-align: left;
    }
    
    th {
        background: #111111;
        color: #d0d0d0;
        font-weight: 600;
    }
    
    td {
        background: #0a0a0a;
        color: #cccccc;
    }
    
    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #0a0a0a;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #333333;
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #444444;
    }
    
    /* Indicador de Digitando */
    .typing-indicator {
        display: inline-flex;
        align-items: center;
        gap: 4px;
        padding: 8px 0;
    }
    
    .typing-indicator span {
        width: 6px;
        height: 6px;
        border-radius: 50%;
        background: #666666;
        animation: typing-pulse 1.4s infinite;
        opacity: 0.6;
    }
    
    .typing-indicator span:nth-child(1) {
        animation-delay: 0s;
    }
    
    .typing-indicator span:nth-child(2) {
        animation-delay: 0.2s;
    }
    
    .typing-indicator span:nth-child(3) {
        animation-delay: 0.4s;
    }
    
    @keyframes typing-pulse {
        0%, 60%, 100% {
            transform: scale(1);
            opacity: 0.6;
        }
        30% {
            transform: scale(1.3);
            opacity: 1;
        }
    }
    
    /* Modo Compacto - Espaçamentos Ultra-Mínimos */
    body.compact-mode {
        padding: 3px !important;
        margin: 0 !important;
        font-size: 12px !important;
    }
    
    body.compact-mode .user,
    body.compact-mode .assistant {
        padding: 4px 6px !important;
        margin: 2px 0 !important;
        border-radius: 4px !important;
        font-size: 11px !important;
    }
    
    body.compact-mode p {
        margin: 2px 0 !important;
        line-height: 1.2 !important;
        font-size: 11px !important;
    }
    
    body.compact-mode ul, 
    body.compact-mode ol {
        margin: 2px 0 !important;
        padding-left: 15px !important;
    }
    
    body.compact-mode li {
        margin: 1px 0 !important;
        line-height: 1.2 !important;
        font-size: 11px !important;
    }
    
    body.compact-mode pre {
        margin: 2px 0 !important;
        padding: 4px !important;
        font-size: 10px !important;
    }
    
    body.compact-mode code {
        padding: 1px 3px !important;
        font-size: 10px !important;
    }
    
    body.compact-mode strong {
        font-size: 10px !important;
    }
    
    body.compact-mode h1, 
    body.compact-mode h2, 
    body.compact-mode h3 {
        margin: 3px 0 !important;
        font-size: 12px !important;
        line-height: 1.1 !important;
    }
</style>
"""


PYQT_STYLES = {
    "main_window": """
        QMainWindow {
            background: #0a0a0a;
        }
    """,
    
    "sidebar": """
        QWidget {
            background: #111111;
            border-right: 1px solid #1a1a1a;
        }
    """,
    
    "sidebar_title": """
        QLabel {
            color: #d0d0d0;
            font-size: 14px;
            font-weight: 600;
            padding: 10px 0;
            background: transparent;
            border: none;
        }
    """,
    
    "new_chat_button": """
        QPushButton {
            background: #1a1a1a;
            color: #d0d0d0;
            border: 1px solid #2a2a2a;
            border-radius: 8px;
            padding: 10px;
            font-size: 13px;
            font-weight: 500;
        }
        QPushButton:hover {
            background: #222222;
            border-color: #3a3a3a;
        }
        QPushButton:pressed {
            background: #1a1a1a;
        }
    """,
    
    "chat_list": """
        QListWidget {
            background: transparent;
            border: none;
            outline: none;
            color: #999999;
            font-size: 13px;
        }
        QListWidget::item {
            padding: 10px;
            border-radius: 6px;
            margin: 2px 0;
        }
        QListWidget::item:hover {
            background: #1a1a1a;
            color: #d0d0d0;
        }
        QListWidget::item:selected {
            background: #1a1a1a;
            color: #d0d0d0;
            border-left: 2px solid #d0d0d0;
        }
    """,
}
