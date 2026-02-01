"""
Renderizador otimizado com JavaScript injection (zero flickering)
"""
import json
import markdown
from typing import List, Tuple
from PyQt6.QtCore import QTimer, QObject, pyqtSignal
from PyQt6.QtWebEngineWidgets import QWebEngineView
from styles import MARKDOWN_CSS
from ollama_service import OllamaService
from logger import get_logger

logger = get_logger(__name__)


class ChatRenderer(QObject):
    """
    Renderizador com JavaScript injection
    Atualiza DOM diretamente sem re-renderizar HTML completo
    """
    
    def __init__(self, web_view: QWebEngineView):
        super().__init__()
        self.web_view = web_view
        self.base_html = MARKDOWN_CSS
        self.accumulated_content = ""
        self.compact_mode = False  # Controla espaçamentos
        
        # Timer para throttling (reduz frequência de updates)
        self.update_timer = QTimer()
        self.update_timer.setSingleShot(True)
        self.update_timer.timeout.connect(self._do_update)
        self.pending_update = False
        
        logger.info("ChatRenderer inicializado (JavaScript mode)")
    
    def set_compact_mode(self, enabled: bool):
        """Ativa/desativa modo compacto (espaçamentos mínimos)"""
        self.compact_mode = enabled
        
        # Aplica/remove classe compact-mode no body via JavaScript
        js_code = f"""
        (function() {{
            if ({str(enabled).lower()}) {{
                document.body.classList.add('compact-mode');
            }} else {{
                document.body.classList.remove('compact-mode');
            }}
        }})();
        """
        self.web_view.page().runJavaScript(js_code)
        logger.debug(f"Modo compacto: {'ATIVADO' if enabled else 'DESATIVADO'}")
    
    def reset(self):
        """Reseta o estado do renderizador"""
        self.base_html = MARKDOWN_CSS
        self.accumulated_content = ""
        self.web_view.setHtml(self.base_html)
        logger.debug("Renderer resetado")
    
    def render_history(self, messages: List[Tuple[str, str]]):
        """Renderiza histórico completo de mensagens"""
        logger.info(f"Renderizando histórico: {len(messages)} mensagens")
        
        html = MARKDOWN_CSS
        
        for role, content in messages:
            if role == "system":
                continue
            
            rendered = markdown.markdown(content, extensions=['fenced_code', 'codehilite'])
            div_class = "user" if role == "user" else "assistant"
            prefix = "Você" if role == "user" else "Ollama"
            html += f"<div class='{div_class}'><strong>{prefix}:</strong> {rendered}</div>"
        
        self.base_html = html
        self.web_view.setHtml(html)
        logger.debug("Histórico renderizado")
    
    def add_user_message(self, content: str):
        """Adiciona mensagem do usuário"""
        logger.debug(f"Adicionando mensagem do usuário: len={len(content)}")
        
        rendered = markdown.markdown(content)
        self.base_html += f"<div class='user'><strong>Você:</strong> {rendered}</div>"
        self.web_view.setHtml(self.base_html)
    
    def start_assistant_message(self):
        """Inicia mensagem do assistente"""
        logger.debug("Iniciando mensagem do assistente")
        
        # Adiciona div com ID único para atualização via JS + indicador de digitando
        self.base_html += """
        <div class='assistant'>
            <strong>Ollama:</strong> 
            <div id='streaming-content'>
                <span class='typing-indicator'>
                    <span></span><span></span><span></span>
                </span>
            </div>
        </div>
        """
        self.web_view.setHtml(self.base_html)
        self.accumulated_content = ""
    
    def add_chunk(self, chunk: str):
        """
        Adiciona chunk e agenda atualização via JavaScript
        Throttling: atualiza a cada 50ms no máximo
        """
        self.accumulated_content += chunk
        self.pending_update = True
        
        # Throttle: só atualiza se timer não estiver ativo
        if not self.update_timer.isActive():
            self.update_timer.start(50)  # 50ms = ~20 FPS (suave para o olho humano)
    
    def _do_update(self):
        """Executa atualização via JavaScript"""
        if not self.pending_update:
            return
        
        # Remove tags thinking
        cleaned = OllamaService.remove_thinking_tags(self.accumulated_content)
        
        # Renderiza markdown
        rendered = markdown.markdown(cleaned, extensions=['fenced_code'])
        
        # Escapa para JavaScript usando json.dumps (preserva HTML)
        escaped = json.dumps(rendered)[1:-1]  # Remove aspas do json.dumps
        
        # Injeta via JavaScript (atualiza apenas o conteúdo, sem re-render)
        js_code = f"""
        (function() {{
            var elem = document.getElementById('streaming-content');
            if (elem) {{
                elem.innerHTML = "{escaped}";
                // Auto-scroll para o final
                window.scrollTo(0, document.body.scrollHeight);
            }}
        }})();
        """
        
        self.web_view.page().runJavaScript(js_code)
        
        logger.debug(f"Atualizado via JS: {len(self.accumulated_content)} chars")
        self.pending_update = False
    
    def finalize_assistant_message(self, full_content: str) -> str:
        """Finaliza mensagem do assistente"""
        logger.info(f"Finalizando mensagem: len={len(full_content)}")
        
        # Para timer de update se estiver ativo
        if self.update_timer.isActive():
            self.update_timer.stop()
        
        # Remove tags thinking
        cleaned = OllamaService.remove_thinking_tags(full_content)
        
        # Renderiza markdown final
        rendered = markdown.markdown(cleaned, extensions=['fenced_code', 'codehilite'])
        
        # Atualiza base_html substituindo o template completo (com typing-indicator)
        template_with_indicator = """<div class='assistant'>
            <strong>Ollama:</strong> 
            <div id='streaming-content'>
                <span class='typing-indicator'>
                    <span></span><span></span><span></span>
                </span>
            </div>
        </div>"""
        
        template_without_indicator = """<div class='assistant'>
            <strong>Ollama:</strong> 
            <div id='streaming-content'></div>
        </div>"""
        
        # Tenta substituir ambos os templates (com e sem indicator)
        if template_with_indicator in self.base_html:
            self.base_html = self.base_html.replace(
                template_with_indicator,
                f"<div class='assistant'><strong>Ollama:</strong> {rendered}</div>"
            )
        elif template_without_indicator in self.base_html:
            self.base_html = self.base_html.replace(
                template_without_indicator,
                f"<div class='assistant'><strong>Ollama:</strong> {rendered}</div>"
            )
        else:
            # Fallback: adiciona ao final
            logger.warning("Template não encontrado, adicionando ao final")
            self.base_html += f"<div class='assistant'><strong>Ollama:</strong> {rendered}</div>"
        
        # Atualiza view
        self.web_view.setHtml(self.base_html)
        
        return cleaned
