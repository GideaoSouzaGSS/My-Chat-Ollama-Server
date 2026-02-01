"""
Camada de acesso a dados - Repository Pattern
"""
import sqlite3
from datetime import datetime
from typing import List, Tuple, Optional
from config import DB_NAME
from logger import get_logger

logger = get_logger(__name__)


class Database:
    """Repository para gerenciar persistência de chats e mensagens"""
    
    def __init__(self):
        logger.info(f"Inicializando database: {DB_NAME}")
        self.conn = sqlite3.connect(DB_NAME)
        self.create_tables()
    
    def create_tables(self):
        """Cria schema do banco"""
        cursor = self.conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS chats (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                created_at TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                chat_id INTEGER,
                role TEXT,
                content TEXT,
                timestamp TIMESTAMP,
                FOREIGN KEY(chat_id) REFERENCES chats(id)
            )
        ''')
        
        self.conn.commit()
        logger.debug("Tabelas criadas/verificadas")
    
    def create_chat(self, title: str = "Nova Conversa") -> int:
        """Cria novo chat"""
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO chats (title, created_at) VALUES (?, ?)",
            (title, datetime.now())
        )
        self.conn.commit()
        chat_id = cursor.lastrowid
        logger.info(f"Chat criado: ID={chat_id}, Title={title}")
        return chat_id
    
    def get_chats(self) -> List[Tuple[int, str]]:
        """Retorna lista de chats"""
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, title FROM chats ORDER BY created_at DESC")
        chats = cursor.fetchall()
        logger.debug(f"Recuperados {len(chats)} chats")
        return chats
    
    def save_message(self, chat_id: int, role: str, content: str):
        """Salva mensagem"""
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO messages (chat_id, role, content, timestamp) VALUES (?, ?, ?, ?)",
            (chat_id, role, content, datetime.now())
        )
        self.conn.commit()
        logger.debug(f"Mensagem salva: chat_id={chat_id}, role={role}, len={len(content)}")
    
    def get_messages(self, chat_id: int) -> List[Tuple[str, str]]:
        """Retorna mensagens de um chat"""
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT role, content FROM messages WHERE chat_id = ? ORDER BY id ASC",
            (chat_id,)
        )
        messages = cursor.fetchall()
        logger.debug(f"Recuperadas {len(messages)} mensagens do chat {chat_id}")
        return messages
    
    def update_chat_title(self, chat_id: int, new_title: str):
        """Atualiza título do chat"""
        cursor = self.conn.cursor()
        cursor.execute("UPDATE chats SET title = ? WHERE id = ?", (new_title, chat_id))
        self.conn.commit()
        logger.info(f"Título atualizado: chat_id={chat_id}, title={new_title}")
    
    def close(self):
        """Fecha conexão"""
        self.conn.close()
        logger.info("Database fechado")
