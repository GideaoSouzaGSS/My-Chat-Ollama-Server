"""
Sistema de logging estruturado
"""
import logging
import sys
from pathlib import Path
from datetime import datetime
from config import LOGS_DIR, LOG_LEVEL, LOG_FORMAT, LOG_FILE


class Logger:
    """Singleton logger para toda a aplicação"""
    
    _instance = None
    _loggers = {}
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._setup_logging()
        return cls._instance
    
    def _setup_logging(self):
        """Configura logging com arquivo rotativo e console"""
        
        # Criar arquivo de log com timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        session_log = LOGS_DIR / f"session_{timestamp}.log"
        
        # Configuração root logger
        logging.basicConfig(
            level=getattr(logging, LOG_LEVEL),
            format=LOG_FORMAT,
            handlers=[
                logging.FileHandler(LOG_FILE, encoding='utf-8'),
                logging.FileHandler(session_log, encoding='utf-8'),
                logging.StreamHandler(sys.stdout)
            ]
        )
        
        self.session_log_path = session_log
    
    def get_logger(self, name: str) -> logging.Logger:
        """Retorna logger nomeado"""
        if name not in self._loggers:
            self._loggers[name] = logging.getLogger(name)
        return self._loggers[name]


# Instância global
logger_manager = Logger()


def get_logger(name: str) -> logging.Logger:
    """Helper function para obter logger"""
    return logger_manager.get_logger(name)
