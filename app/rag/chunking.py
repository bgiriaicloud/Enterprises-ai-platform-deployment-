import logging
from typing import List

logger = logging.getLogger(__name__)

def recursive_chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
    """Splits raw text strings recursively using paragraph/newline demarcations."""
    logger.info("Splitting text recursively into semantic blocks...")
    if len(text) <= chunk_size:
        return [text]
    # Simple semantic splitting simulator
    words = text.split()
    chunks = []
    current_chunk: List[str] = []
    current_length = 0
    
    for word in words:
        current_chunk.append(word)
        current_length += len(word) + 1
        if current_length >= chunk_size:
            chunks.append(" ".join(current_chunk))
            # Shift overlap
            current_chunk = current_chunk[-overlap:] if len(current_chunk) > overlap else current_chunk
            current_length = sum(len(w) + 1 for w in current_chunk)
            
    if current_chunk:
        chunks.append(" ".join(current_chunk))
        
    return chunks
