import logging
import chromadb
from chromadb.config import Settings
from app.utils.config import settings

logger = logging.getLogger(__name__)

def initialize_chromadb_client():
    """Create ChromaDB HTTP client or fallback to local in-memory storage."""
    try:
        if settings.CHROMADB_HOST:
            logger.info(f"Connecting to ChromaDB HTTP client at {settings.CHROMADB_HOST}:{settings.CHROMADB_PORT}")
            client = chromadb.HttpClient(
                host=settings.CHROMADB_HOST,
                port=settings.CHROMADB_PORT,
                settings=Settings(anonymized_telemetry=False)
            )
            return client
    except Exception as e:
        logger.warning(f"Could not connect to ChromaDB host: {e}. Falling back to Ephemeral client.")
        
    # Ephemeral memory fallback for easy local runs without docker
    return chromadb.EphemeralClient(settings=Settings(anonymized_telemetry=False))

chroma_client = initialize_chromadb_client()
