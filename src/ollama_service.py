"""
Serviço de integração com Ollama API
"""
import requests
import json
import re
from typing import List, Dict, Callable
from PyQt6.QtCore import QThread, pyqtSignal
from config import OLLAMA_HOST
from logger import get_logger

logger = get_logger(__name__)


class OllamaService:
    """Service para comunicação com Ollama"""
    
    @staticmethod
    def get_models() -> List[str]:
        """Retorna lista de modelos disponíveis"""
        try:
            logger.info(f"Buscando modelos em {OLLAMA_HOST}")
            resp = requests.get(f"{OLLAMA_HOST}/api/tags", timeout=5)
            
            if resp.status_code == 200:
                models = [m['name'] for m in resp.json().get('models', [])]
                logger.info(f"Modelos encontrados: {models}")
                return models
            else:
                logger.error(f"Erro ao buscar modelos: status={resp.status_code}")
                return []
                
        except Exception as e:
            logger.error(f"Exceção ao buscar modelos: {e}")
            return []
    
    @staticmethod
    def remove_thinking_tags(text: str) -> str:
        """Remove tags <thinking> do conteúdo"""
        # Remove blocos thinking completos
        text = re.sub(r'<thinking>.*?</thinking>', '', text, flags=re.DOTALL)
        # Remove tags thinking abertas/fechadas soltas
        text = re.sub(r'</?thinking>', '', text)
        return text


class OllamaWorker(QThread):
    """Worker thread para streaming de respostas do Ollama"""
    
    chunk_received = pyqtSignal(str)
    finished = pyqtSignal()
    error_occurred = pyqtSignal(str)
    
    def __init__(self, model: str, messages: List[Dict[str, str]]):
        super().__init__()
        self.model = model
        self.messages = messages
        logger.info(f"Worker criado: model={model}, messages_count={len(messages)}")
    
    def run(self):
        """Executa requisição streaming"""
        try:
            logger.info("Iniciando streaming...")
            
            payload = {
                "model": self.model,
                "messages": self.messages,
                "stream": True
            }
            
            response = requests.post(
                f"{OLLAMA_HOST}/api/chat",
                json=payload,
                stream=True,
                timeout=300
            )
            response.raise_for_status()
            
            chunk_count = 0
            for line in response.iter_lines():
                if line:
                    body = json.loads(line)
                    
                    if "message" in body and "content" in body["message"]:
                        content = body["message"]["content"]
                        self.chunk_received.emit(content)
                        chunk_count += 1
                    
                    if body.get("done", False):
                        logger.info(f"Streaming finalizado: {chunk_count} chunks recebidos")
                        break
            
            self.finished.emit()
            
        except Exception as e:
            error_msg = str(e)
            logger.error(f"Erro no streaming: {error_msg}", exc_info=True)
            self.error_occurred.emit(error_msg)
