"""
Aplicação principal - Ollama AI Chat
Arquitetura: MVC com Service Layer e Repository Pattern
"""
import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QComboBox, QPushButton, QLineEdit, QProgressBar, QListWidget,
    QSplitter, QLabel, QSystemTrayIcon, QMenu
)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QIcon, QAction
from PyQt6.QtWebEngineWidgets import QWebEngineView
from pynput import keyboard
import qtawesome as qta  # Ícones FontAwesome profissionais

from config import *
from logger import get_logger
from database import Database
from ollama_service import OllamaService, OllamaWorker
from chat_renderer import ChatRenderer
from styles import PYQT_STYLES

logger = get_logger(__name__)


class ChatWindow(QMainWindow):
    """
    Janela principal da aplicação
    Responsabilidades: UI, coordenação entre componentes
    """
    
    def __init__(self):
        super().__init__()
        logger.info("=== Iniciando Ollama AI Chat ===")
        
        # Dependências
        self.db = Database()
        self.ollama_service = OllamaService()
        
        # Estado
        self.current_chat_id = None
        self.senior_mode = False  # Modo Senior (oculto em compacto)
        self.compact_mode = False  # Modo Compacto (substitui senior quando ativo)
        self.current_worker = None
        self.current_response_buffer = ""
        
        # Setup UI
        self._setup_window()
        self._setup_ui()
        self._setup_tray_icon()  # Ícone na bandeja do sistema
        self._setup_hotkeys()
        
        # Inicialização
        self._load_models()
        self._refresh_chat_list()
        self.new_chat()
        
        logger.info("ChatWindow inicializado com sucesso")
    
    def _setup_window(self):
        """Configura propriedades da janela"""
        self.setWindowTitle(WINDOW_TITLE)
        self.resize(WINDOW_WIDTH, WINDOW_HEIGHT)
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint | 
            Qt.WindowType.WindowStaysOnTopHint
        )
        self.setWindowOpacity(OPACITY_LEVEL)
        self.setStyleSheet(PYQT_STYLES["main_window"])
        
        self.old_pos = None  # Para drag da janela
    
    def _setup_ui(self):
        """Constrói interface"""
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QHBoxLayout(main_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        # Sidebar (armazenada para ocultar em modo compacto)
        self.sidebar = self._create_sidebar()
        
        # Content area
        content = self._create_content_area()
        
        # Splitter
        splitter = QSplitter(Qt.Orientation.Horizontal)
        splitter.addWidget(self.sidebar)
        splitter.addWidget(content)
        splitter.setSizes([250, 950])
        
        main_layout.addWidget(splitter)
    
    def _create_sidebar(self) -> QWidget:
        """Cria sidebar com histórico"""
        sidebar = QWidget()
        sidebar.setStyleSheet(PYQT_STYLES["sidebar"])
        
        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(10)
        
        # Título
        title = QLabel("  Conversas")
        title.setStyleSheet(PYQT_STYLES["sidebar_title"])
        layout.addWidget(title)
        
        # Botão nova conversa
        btn_new = QPushButton("  Nova Conversa")
        btn_new.setIcon(qta.icon('fa5s.plus', color='#d0d0d0'))
        btn_new.setStyleSheet(PYQT_STYLES["new_chat_button"])
        btn_new.clicked.connect(self.new_chat)
        layout.addWidget(btn_new)
        
        # Lista de chats
        self.chat_list = QListWidget()
        self.chat_list.setStyleSheet(PYQT_STYLES["chat_list"])
        self.chat_list.itemClicked.connect(self._load_selected_chat)
        layout.addWidget(self.chat_list)
        
        return sidebar
    
    def _create_content_area(self) -> QWidget:
        """Cria área de conteúdo principal"""
        content = QWidget()
        content.setStyleSheet("QWidget { background: transparent; }")
        
        self.content_layout = QVBoxLayout(content)
        self.content_layout.setContentsMargins(20, 20, 20, 20)
        self.content_layout.setSpacing(15)
        
        # Header
        header = self._create_header()
        self.content_layout.addWidget(header)
        
        # Chat view
        self.chat_view = QWebEngineView()
        self.chat_view.setStyleSheet("""
            QWebEngineView {
                background: transparent;
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 12px;
            }
        """)
        
        # Renderer
        self.renderer = ChatRenderer(self.chat_view)
        
        self.content_layout.addWidget(self.chat_view)
        
        # Input area
        input_widget = self._create_input_area()
        self.content_layout.addWidget(input_widget)
        
        return content
    
    def _create_header(self) -> QWidget:
        """Cria header com controles"""
        header = QWidget()
        header.setStyleSheet("""
            QWidget {
                background: #111111;
                border: 1px solid #1a1a1a;
                border-radius: 8px;
                padding: 8px;
            }
        """)
        
        self.header_layout = QHBoxLayout(header)
        self.header_layout.setContentsMargins(15, 10, 15, 10)
        
        # Label modelo
        self.lbl_model = QLabel("Modelo:")
        self.lbl_model.setStyleSheet("""
            QLabel {
                color: #d0d0d0;
                font-size: 13px;
                font-weight: 500;
                background: transparent;
                border: none;
            }
        """)
        self.header_layout.addWidget(self.lbl_model)
        
        # Combo modelos
        self.combo_models = QComboBox()
        self.combo_models.setStyleSheet("""
            QComboBox {
                background: #1a1a1a;
                color: #d0d0d0;
                border: 1px solid #2a2a2a;
                border-radius: 6px;
                padding: 6px 10px;
                font-size: 12px;
                min-width: 180px;
            }
            QComboBox:hover {
                background: #222222;
                border-color: #3a3a3a;
            }
            QComboBox QAbstractItemView {
                background: #0a0a0a;
                color: #d0d0d0;
                selection-background-color: #1a1a1a;
            }
        """)
        self.header_layout.addWidget(self.combo_models)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 0)
        self.progress_bar.setVisible(False)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                background: #0a0a0a;
                border: 1px solid #1a1a1a;
                border-radius: 4px;
                height: 8px;
            }
            QProgressBar::chunk {
                background: #d0d0d0;
                border-radius: 4px;
            }
        """)
        self.header_layout.addWidget(self.progress_bar)
        
        self.header_layout.addStretch()
        
        # Botão Senior Mode (oculto em modo compacto)
        self.btn_senior = QPushButton("  Senior")
        self.btn_senior.setIcon(qta.icon('fa5s.user-tie', color='#d0d0d0'))
        self.btn_senior.setCheckable(True)
        self.btn_senior.setFixedSize(90, 35)
        self.btn_senior.clicked.connect(self._toggle_senior_mode)
        self._update_senior_button_style()
        self.header_layout.addWidget(self.btn_senior)
        
        # Botão Nova Conversa (visível apenas em modo compacto)
        self.btn_new_chat = QPushButton("")
        self.btn_new_chat.setIcon(qta.icon('fa5s.plus-circle', color='#d0d0d0'))
        self.btn_new_chat.setFixedSize(35, 35)
        self.btn_new_chat.setToolTip("Nova Conversa")
        self.btn_new_chat.setStyleSheet("""
            QPushButton {
                background: #1a1a1a;
                color: #d0d0d0;
                border: 1px solid #2a2a2a;
                border-radius: 6px;
            }
            QPushButton:hover {
                background: #222222;
                border-color: #3a3a3a;
            }
        """)
        self.btn_new_chat.clicked.connect(self.new_chat)
        self.btn_new_chat.hide()  # Oculto por padrão
        self.header_layout.addWidget(self.btn_new_chat)
        
        # Botão Modo Compacto
        self.btn_compact = QPushButton("  Compacto")
        self.btn_compact.setIcon(qta.icon('fa5s.compress', color='#d0d0d0'))
        self.btn_compact.setCheckable(True)
        self.btn_compact.setFixedSize(110, 35)
        self.btn_compact.clicked.connect(self._toggle_compact_mode)
        self._update_compact_button_style()
        self.header_layout.addWidget(self.btn_compact)
        
        # Botão minimizar
        btn_min = QPushButton("−")
        btn_min.setFixedSize(35, 35)
        btn_min.setStyleSheet("""
            QPushButton {
                background: #1a1a1a;
                color: #d0d0d0;
                border: 1px solid #2a2a2a;
                border-radius: 6px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: #222222;
                border-color: #3a3a3a;
            }
        """)
        btn_min.clicked.connect(self._toggle_visibility)
        self.header_layout.addWidget(btn_min)
        
        return header
    
    def _create_input_area(self) -> QWidget:
        """Cria área de input"""
        widget = QWidget()
        widget.setStyleSheet("""
            QWidget {
                background: #111111;
                border: 1px solid #1a1a1a;
                border-radius: 8px;
                padding: 5px;
            }
        """)
        
        self.input_layout = QHBoxLayout(widget)
        self.input_layout.setContentsMargins(10, 10, 10, 10)
        self.input_layout.setSpacing(10)
        
        # Input field
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Digite sua mensagem...")
        self.input_field.setStyleSheet("""
            QLineEdit {
                background: #0a0a0a;
                color: #d0d0d0;
                border: 1px solid #1a1a1a;
                border-radius: 6px;
                padding: 10px 12px;
                font-size: 13px;
            }
            QLineEdit:focus {
                background: #0f0f0f;
                border-color: #2a2a2a;
            }
        """)
        self.input_field.returnPressed.connect(self.send_message)
        self.input_layout.addWidget(self.input_field)
        
        # Send button
        self.btn_send = QPushButton("  Enviar")
        self.btn_send.setIcon(qta.icon('fa5s.paper-plane', color='#0a0a0a'))
        self.btn_send.setStyleSheet("""
            QPushButton {
                background: #d0d0d0;
                color: #0a0a0a;
                border: none;
                border-radius: 6px;
                padding: 10px 20px;
                font-size: 13px;
                font-weight: 600;
                min-width: 80px;
            }
            QPushButton:hover {
                background: #c0c0c0;
            }
            QPushButton:disabled {
                background: #333333;
                color: #666666;
            }
        """)
        self.btn_send.clicked.connect(self.send_message)
        self.input_layout.addWidget(self.btn_send)
        
        return widget
    
    def _load_models(self):
        """Carrega modelos disponíveis"""
        logger.info("Carregando modelos...")
        models = self.ollama_service.get_models()
        
        if models:
            self.combo_models.addItems(models)
        else:
            self.combo_models.addItem("⚠️ Ollama não conectado")
    
    def _refresh_chat_list(self):
        """Atualiza lista de chats"""
        logger.debug("Atualizando lista de chats")
        self.chat_list.clear()
        
        chats = self.db.get_chats()
        for chat_id, title in chats:
            self.chat_list.addItem(f"{chat_id}: {title}")
    
    def new_chat(self):
        """Cria nova conversa"""
        logger.info("Criando nova conversa")
        
        self.current_chat_id = self.db.create_chat()
        self.renderer.reset()
        self._refresh_chat_list()
        
        # Injeta prompt baseado no modo ativo
        if self.compact_mode:
            logger.info("Modo Compacto ativado - injetando prompt")
            self.db.save_message(self.current_chat_id, "system", COMPACT_MODE_PROMPT)
        elif self.senior_mode:
            logger.info("Modo Senior ativado - injetando prompt")
            self.db.save_message(self.current_chat_id, "system", SENIOR_MODE_PROMPT)
    
    def _load_selected_chat(self, item):
        """Carrega chat selecionado"""
        chat_id = int(item.text().split(":")[0])
        logger.info(f"Carregando chat {chat_id}")
        
        self.current_chat_id = chat_id
        messages = self.db.get_messages(chat_id)
        self.renderer.render_history(messages)
    
    def send_message(self):
        """Envia mensagem"""
        text = self.input_field.text().strip()
        if not text:
            return
        
        logger.info(f"Enviando mensagem: '{text[:50]}...'")
        
        # Salva mensagem do usuário
        self.db.save_message(self.current_chat_id, "user", text)
        
        # Renderiza mensagem do usuário
        self.renderer.add_user_message(text)
        self.input_field.clear()
        
        # Prepara payload
        model = self.combo_models.currentText()
        messages = self.db.get_messages(self.current_chat_id)
        payload = [{"role": r, "content": c} for r, c in messages]
        
        # Inicia worker
        self.progress_bar.setVisible(True)
        self.input_field.setDisabled(True)
        self.btn_send.setDisabled(True)
        
        self.current_response_buffer = ""
        self.renderer.start_assistant_message()
        
        self.current_worker = OllamaWorker(model, payload)
        self.current_worker.chunk_received.connect(self._handle_chunk)
        self.current_worker.finished.connect(self._handle_finished)
        self.current_worker.error_occurred.connect(self._handle_error)
        self.current_worker.start()
    
    def _handle_chunk(self, chunk: str):
        """Processa chunk recebido"""
        self.current_response_buffer += chunk
        self.renderer.add_chunk(chunk)
    
    def _handle_finished(self):
        """Finaliza resposta"""
        logger.info("Resposta finalizada")
        
        self.progress_bar.setVisible(False)
        self.input_field.setDisabled(False)
        self.btn_send.setDisabled(False)
        self.input_field.setFocus()
        
        # Finaliza renderização
        cleaned_content = self.renderer.finalize_assistant_message(
            self.current_response_buffer
        )
        
        # Fragmenta resposta se Modo Compacto ativo
        if self.compact_mode:
            from text_utils import fragment_long_response, add_continuation_marker
            
            fragments = fragment_long_response(cleaned_content, COMPACT_MAX_RESPONSE_LENGTH)
            
            if len(fragments) > 1:
                logger.info(f"Resposta fragmentada em {len(fragments)} partes")
                
                # Salva cada fragmento como mensagem separada
                for i, fragment in enumerate(fragments):
                    is_last = (i == len(fragments) - 1)
                    fragment_with_marker = add_continuation_marker(fragment, is_last)
                    
                    self.db.save_message(self.current_chat_id, "assistant", fragment_with_marker)
                    
                    # Renderiza fragmento
                    import markdown
                    rendered = markdown.markdown(fragment_with_marker, extensions=['fenced_code', 'codehilite'])
                    self.renderer.base_html += f"<div class='assistant'><strong>Ollama:</strong> {rendered}</div>"
                
                # Atualiza view com todos os fragmentos
                self.chat_view.setHtml(self.renderer.base_html)
            else:
                # Resposta curta, salva normalmente
                self.db.save_message(self.current_chat_id, "assistant", cleaned_content)
        else:
            # Modo normal, salva sem fragmentar
            self.db.save_message(self.current_chat_id, "assistant", cleaned_content)
        
        # Atualiza título se primeira mensagem
        messages = self.db.get_messages(self.current_chat_id)
        if len(messages) <= 2:
            # Usa primeira mensagem do usuário como título
            for role, content in messages:
                if role == "user":
                    title = content[:30] + "..."
                    self.db.update_chat_title(self.current_chat_id, title)
                    self._refresh_chat_list()
                    break
    
    def _handle_error(self, error: str):
        """Trata erro"""
        logger.error(f"Erro na resposta: {error}")
        
        self.progress_bar.setVisible(False)
        self.input_field.setDisabled(False)
        self.btn_send.setDisabled(False)
        
        # TODO: Mostrar erro na UI
    
    def _toggle_compact_mode(self):
        """Toggle modo compacto"""
        was_active = self.compact_mode
        self.compact_mode = self.btn_compact.isChecked()
        self._update_compact_button_style()
        
        logger.info(f"Modo Compacto: {'ATIVADO' if self.compact_mode else 'DESATIVADO'}")
        
        # Oculta/mostra sidebar
        if self.compact_mode:
            self.sidebar.hide()
        else:
            self.sidebar.show()
        
        # Oculta/mostra botão Senior e Nova Conversa
        if self.compact_mode:
            self.btn_senior.hide()
            self.btn_new_chat.show()  # Mostra no modo compacto
            # Desativa Senior se estava ativo
            if self.senior_mode:
                self.senior_mode = False
                self.btn_senior.setChecked(False)
        else:
            self.btn_senior.show()
            self.btn_new_chat.hide()  # Oculta no modo normal
        
        # Aplica CSS compacto no renderer
        self.renderer.set_compact_mode(self.compact_mode)
        
        # Ajustes de Espaçamento e Visibilidade Ultra-Compacta
        if self.compact_mode:
            self.content_layout.setContentsMargins(2, 2, 2, 2)
            self.content_layout.setSpacing(2)
            self.header_layout.setContentsMargins(2, 2, 2, 2)
            self.header_layout.setSpacing(2)
            self.lbl_model.hide()
            
            # Forçar combo_models a ser bem pequeno
            self.combo_models.setMinimumWidth(60)
            self.combo_models.setMaximumWidth(100)
            self.combo_models.setStyleSheet("""
                QComboBox {
                    background: #1a1a1a;
                    color: #d0d0d0;
                    border: 1px solid #2a2a2a;
                    border-radius: 4px;
                    padding: 1px 3px;
                    font-size: 10px;
                }
            """)
            
            # Ajustar input
            self.input_field.setStyleSheet("""
                QLineEdit {
                    background: #0a0a0a;
                    color: #d0d0d0;
                    border: 1px solid #1a1a1a;
                    border-radius: 4px;
                    padding: 4px 6px;
                    font-size: 11px;
                }
            """)
            self.input_layout.setContentsMargins(2, 2, 2, 2)
            self.input_layout.setSpacing(2)
            self.btn_send.setText("")  # Remove texto
            self.btn_send.setFixedSize(28, 28)
            
            # Redimensiona e TRAVA
            self.setMinimumWidth(0)
            self.setFixedWidth(COMPACT_WIDTH)
            self.setFixedHeight(COMPACT_HEIGHT)
            logger.debug(f"Janela FORÇADA para: {COMPACT_WIDTH}x{COMPACT_HEIGHT}")
        else:
            # Restaurar modo normal
            self.setMinimumWidth(800)
            self.setMaximumWidth(16777215)
            self.setMinimumHeight(600)
            self.setMaximumHeight(16777215)
            
            self.content_layout.setContentsMargins(20, 20, 20, 20)
            self.content_layout.setSpacing(15)
            self.header_layout.setContentsMargins(15, 10, 15, 10)
            self.header_layout.setSpacing(10)
            self.lbl_model.show()
            self.combo_models.setMinimumWidth(180)
            self.combo_models.setMaximumWidth(16777215)
            self.combo_models.setStyleSheet("""
                QComboBox {
                    background: #1a1a1a;
                    color: #d0d0d0;
                    border: 1px solid #2a2a2a;
                    border-radius: 6px;
                    padding: 6px 10px;
                    font-size: 12px;
                }
            """)
            self.input_field.setStyleSheet("""
                QLineEdit {
                    background: #0a0a0a;
                    color: #d0d0d0;
                    border: 1px solid #1a1a1a;
                    border-radius: 6px;
                    padding: 10px 12px;
                    font-size: 13px;
                }
            """)
            self.input_layout.setContentsMargins(10, 10, 10, 10)
            self.input_layout.setSpacing(10)
            self.btn_send.setText("  Enviar")
            self.btn_send.setFixedSize(100, 35)
            
            self.resize(WINDOW_WIDTH, WINDOW_HEIGHT)
            logger.debug(f"Janela restaurada: {WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        
        # Se ativou o modo e tem conversa ativa
        if self.compact_mode and not was_active and self.current_chat_id:
            # Verifica se já tem prompt system
            messages = self.db.get_messages(self.current_chat_id)
            has_system = any(role == "system" for role, _ in messages)
            
            if not has_system:
                logger.info("Injetando prompt Compacto na conversa atual")
                # Injeta no início da conversa
                cursor = self.db.conn.cursor()
                cursor.execute("""
                    INSERT INTO messages (chat_id, role, content, timestamp)
                    SELECT ?, 'system', ?, MIN(timestamp)
                    FROM messages
                    WHERE chat_id = ?
                """, (self.current_chat_id, COMPACT_MODE_PROMPT, self.current_chat_id))
                self.db.conn.commit()
                logger.debug("Prompt Compacto injetado com sucesso")
    
    def _update_compact_button_style(self):
        """Atualiza estilo do botão compacto"""
        if self.compact_mode:
            # Ativo: fundo claro, ícone escuro, SEM TEXTO no compacto
            self.btn_compact.setIcon(qta.icon('fa5s.compress', color='#0a0a0a'))
            self.btn_compact.setText("")
            self.btn_compact.setFixedSize(35, 35)
            style = """
                QPushButton {
                    background: #d0d0d0;
                    color: #0a0a0a;
                    border: none;
                    border-radius: 6px;
                    font-size: 12px;
                    font-weight: 600;
                }
            """
        else:
            # Inativo: fundo escuro, ícone claro, COM TEXTO no normal
            self.btn_compact.setIcon(qta.icon('fa5s.compress', color='#d0d0d0'))
            self.btn_compact.setText("  Compacto")
            self.btn_compact.setFixedSize(110, 35)
            style = """
                QPushButton {
                    background: #1a1a1a;
                    color: #d0d0d0;
                    border: 1px solid #2a2a2a;
                    border-radius: 6px;
                    font-size: 12px;
                    font-weight: 500;
                }
                QPushButton:hover {
                    background: #222222;
                    border-color: #3a3a3a;
                }
            """
        self.btn_compact.setStyleSheet(style)
    
    def _toggle_senior_mode(self):
        """Toggle modo senior"""
        was_active = self.senior_mode
        self.senior_mode = self.btn_senior.isChecked()
        self._update_senior_button_style()
        
        logger.info(f"Modo Senior: {'ATIVADO' if self.senior_mode else 'DESATIVADO'}")
        
        # Se ativou o modo e tem conversa ativa
        if self.senior_mode and not was_active and self.current_chat_id:
            # Verifica se já tem prompt system
            messages = self.db.get_messages(self.current_chat_id)
            has_system = any(role == "system" for role, _ in messages)
            
            if not has_system:
                logger.info("Injetando prompt Senior na conversa atual")
                # Injeta no início da conversa
                cursor = self.db.conn.cursor()
                cursor.execute("""
                    INSERT INTO messages (chat_id, role, content, timestamp)
                    SELECT ?, 'system', ?, MIN(timestamp)
                    FROM messages
                    WHERE chat_id = ?
                """, (self.current_chat_id, SENIOR_MODE_PROMPT, self.current_chat_id))
                self.db.conn.commit()
                logger.debug("Prompt Senior injetado com sucesso")
    
    def _update_senior_button_style(self):
        """Atualiza estilo do botão senior"""
        if self.senior_mode:
            # Ativo: fundo claro, ícone escuro
            self.btn_senior.setIcon(qta.icon('fa5s.user-tie', color='#0a0a0a'))
            style = """
                QPushButton {
                    background: #d0d0d0;
                    color: #0a0a0a;
                    border: none;
                    border-radius: 6px;
                    font-size: 12px;
                    font-weight: 600;
                }
            """
        else:
            # Inativo: fundo escuro, ícone claro
            self.btn_senior.setIcon(qta.icon('fa5s.user-tie', color='#d0d0d0'))
            style = """
                QPushButton {
                    background: #1a1a1a;
                    color: #d0d0d0;
                    border: 1px solid #2a2a2a;
                    border-radius: 6px;
                    font-size: 12px;
                    font-weight: 500;
                }
                QPushButton:hover {
                    background: #222222;
                    border-color: #3a3a3a;
                }
            """
        self.btn_senior.setStyleSheet(style)
    
    def _toggle_visibility(self):
        """Toggle visibilidade da janela"""
        # Se está minimizada ou oculta, mostra
        if self.isMinimized() or not self.isVisible():
            self.showNormal()
            self.activateWindow()
            self.raise_()  # Traz para frente
            self.input_field.setFocus()
            logger.debug("Janela exibida")
        else:
            # Se está visível e não minimizada, oculta
            self.hide()
            logger.debug("Janela ocultada")
    
    def _setup_hotkeys(self):
        """Configura atalhos globais"""
        from PyQt6.QtCore import QTimer
        
        def on_activate():
            # Usa QTimer para executar na thread principal do Qt
            QTimer.singleShot(0, self._toggle_visibility)
        
        try:
            listener = keyboard.GlobalHotKeys({
                '<ctrl>+<106>': on_activate,  # Numpad *
                '<ctrl>+*': on_activate
            })
            listener.start()
            logger.info("Hotkeys configurados: Ctrl+*")
        except Exception as e:
            logger.error(f"Erro ao configurar hotkeys: {e}")
    
    def _setup_tray_icon(self):
        """Configura ícone na bandeja do sistema"""
        # Cria ícone FontAwesome profissional
        self.tray_icon = QSystemTrayIcon(self)
        icon = qta.icon('fa5s.comments', color='#d0d0d0')
        self.tray_icon.setIcon(icon)
        self.tray_icon.setToolTip("Ollama AI Chat - Ctrl+* para mostrar")
        
        # Cria menu de contexto
        tray_menu = QMenu()
        
        # Ação: Mostrar/Ocultar
        show_action = QAction("Mostrar/Ocultar", self)
        show_action.triggered.connect(self._toggle_visibility)
        tray_menu.addAction(show_action)
        
        # Ação: Nova Conversa
        new_chat_action = QAction("Nova Conversa", self)
        new_chat_action.triggered.connect(self.new_chat)
        tray_menu.addAction(new_chat_action)
        
        tray_menu.addSeparator()
        
        # Ação: Sair
        quit_action = QAction("Sair", self)
        quit_action.triggered.connect(QApplication.quit)
        tray_menu.addAction(quit_action)
        
        # Define menu e mostra ícone
        self.tray_icon.setContextMenu(tray_menu)
        self.tray_icon.activated.connect(self._on_tray_activated)
        self.tray_icon.show()
        
        logger.info("System Tray Icon configurado")
    
    def _on_tray_activated(self, reason):
        """Callback quando clica no ícone da bandeja"""
        if reason == QSystemTrayIcon.ActivationReason.Trigger:
            # Clique simples: toggle visibility
            self._toggle_visibility()
    
    # Drag da janela
    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.old_pos = event.globalPosition().toPoint()
    
    def mouseMoveEvent(self, event):
        if self.old_pos:
            delta = event.globalPosition().toPoint() - self.old_pos
            self.move(self.pos() + delta)
            self.old_pos = event.globalPosition().toPoint()
    
    def mouseReleaseEvent(self, event):
        self.old_pos = None
    
    def closeEvent(self, event):
        """Cleanup ao fechar"""
        logger.info("Fechando aplicação")
        self.db.close()
        event.accept()


def main():
    """Entry point"""
    app = QApplication(sys.argv)
    window = ChatWindow()
    window.show()
    
    logger.info("Aplicação iniciada")
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
