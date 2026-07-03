import logging
from typing import List, Dict, Any
from app.rag.vector_database import query_vector_db
from app.rag.reranker import cross_encoder_rerank

logger = logging.getLogger(__name__)

async def hybrid_retrieve_context(query: str, top_k: int = 5) -> List[Dict[str, Any]]:
    """Query semantic vector hits and keyword matches, combined with cross-encoder rerankers."""
    logger.info(f"Executing hybrid retrieval for query: '{query}'")
    
    # Simple semantic db query wrapper
    hits = await query_vector_db("corporate_knowledge", query, top_k=top_k * 2)
    
    # Reranking filters
    reranked = cross_encoder_rerank(query, hits)
    
    return reranked[:top_k]
