"""
Utilitários para processamento de texto
"""
import re
from typing import List
from logger import get_logger

logger = get_logger(__name__)


def fragment_long_response(text: str, max_length: int = 300) -> List[str]:
    """
    Fragmenta resposta longa em múltiplos chunks
    Tenta quebrar em pontos naturais (parágrafos, frases, bullets)
    
    Args:
        text: Texto a fragmentar
        max_length: Tamanho máximo de cada fragmento
        
    Returns:
        Lista de fragmentos
    """
    if len(text) <= max_length:
        return [text]
    
    fragments = []
    
    # Tenta quebrar por parágrafos primeiro
    paragraphs = text.split('\n\n')
    
    current_fragment = ""
    
    for para in paragraphs:
        para = para.strip()
        if not para:
            continue
        
        # Se parágrafo cabe no fragmento atual
        if len(current_fragment) + len(para) + 2 <= max_length:
            if current_fragment:
                current_fragment += "\n\n" + para
            else:
                current_fragment = para
        else:
            # Salva fragmento atual se não vazio
            if current_fragment:
                fragments.append(current_fragment)
                current_fragment = ""
            
            # Se parágrafo é muito grande, quebra por frases
            if len(para) > max_length:
                sentences = _split_by_sentences(para)
                
                for sentence in sentences:
                    if len(current_fragment) + len(sentence) + 1 <= max_length:
                        if current_fragment:
                            current_fragment += " " + sentence
                        else:
                            current_fragment = sentence
                    else:
                        if current_fragment:
                            fragments.append(current_fragment)
                        
                        # Se frase ainda é muito grande, quebra por palavras
                        if len(sentence) > max_length:
                            words = sentence.split()
                            current_fragment = ""
                            
                            for word in words:
                                if len(current_fragment) + len(word) + 1 <= max_length:
                                    if current_fragment:
                                        current_fragment += " " + word
                                    else:
                                        current_fragment = word
                                else:
                                    if current_fragment:
                                        fragments.append(current_fragment)
                                    current_fragment = word
                        else:
                            current_fragment = sentence
            else:
                current_fragment = para
    
    # Adiciona último fragmento
    if current_fragment:
        fragments.append(current_fragment)
    
    logger.debug(f"Texto fragmentado: {len(text)} chars → {len(fragments)} fragmentos")
    
    return fragments


def _split_by_sentences(text: str) -> List[str]:
    """
    Divide texto em frases
    Tenta identificar pontos finais, exclamações, interrogações
    """
    # Regex para quebrar em pontos finais (mas não em abreviações comuns)
    pattern = r'(?<!\w\.\w.)(?<![A-Z][a-z]\.)(?<=\.|\?|\!)\s'
    sentences = re.split(pattern, text)
    
    return [s.strip() for s in sentences if s.strip()]


def add_continuation_marker(fragment: str, is_last: bool = False) -> str:
    """
    Adiciona marcador de continuação ao fragmento
    
    Args:
        fragment: Fragmento de texto
        is_last: Se é o último fragmento
        
    Returns:
        Fragmento com marcador
    """
    if is_last:
        return fragment
    else:
        return fragment + "\n\n▶️ *continua...*"


def should_fragment(text: str, max_length: int = 300) -> bool:
    """
    Verifica se texto precisa ser fragmentado
    
    Args:
        text: Texto a verificar
        max_length: Tamanho máximo
        
    Returns:
        True se precisa fragmentar
    """
    return len(text) > max_length
