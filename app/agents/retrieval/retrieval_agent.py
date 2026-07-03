import logging
from typing import Dict, Any
from app.agents.base_agent import BaseAgent
from app.agents.retrieval.vector_search import query_vector_database
from app.agents.retrieval.embeddings import generate_text_embedding
from app.agents.retrieval.reranker import rerank_retrieval_hits

logger = logging.getLogger(__name__)

class RetrievalAgent(BaseAgent):
    """Retrieval agent querying vector databases, creating embeddings, and reranking context."""
    def __init__(self):
        super().__init__(
            name="Retrieval",
            default_model="gemini-1.5-flash",
            system_prompt="You are the Retrieval Agent. Extract and sort context from databases."
        )
        self.register_tool("vector_search", query_vector_database)
        self.register_tool("embeddings", generate_text_embedding)
        self.register_tool("reranker", rerank_retrieval_hits)

    async def run(self, task_description: str, context: Dict[str, Any]) -> Dict[str, Any]:
        logger.info(f"{self.name} processing: '{task_description}'")
        
        # Ingest steps
        vector = generate_text_embedding(task_description)
        hits = await query_vector_database("corporate_knowledge", vector)
        sorted_hits = rerank_retrieval_hits(task_description, hits)
        
        return {
            "query": task_description,
            "results": sorted_hits
        }
