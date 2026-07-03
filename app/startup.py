import logging
import asyncio
from app.database.postgres import db_engine
from app.database.redis import redis_client
from app.database.chromadb import chroma_client
from app.utils.config import settings

logger = logging.getLogger(__name__)

async def run_startup_checks() -> bool:
    """Run async connection checks for PostgreSQL, Redis, and ChromaDB."""
    logger.info("Initializing system startup checks...")
    
    # Check PostgreSQL
    try:
        async with db_engine.begin() as conn:
            await conn.execute("SELECT 1")
        logger.info("✅ PostgreSQL connection verified successfully.")
    except Exception as e:
        logger.error(f"❌ PostgreSQL connection failed: {e}")
        if settings.APP_ENV == "production":
            raise e

    # Check Redis
    try:
        await redis_client.ping()
        logger.info("✅ Redis connection verified successfully.")
    except Exception as e:
        logger.error(f"❌ Redis connection failed: {e}")
        if settings.APP_ENV == "production":
            raise e

    # Check ChromaDB (or mock if local)
    try:
        chroma_client.heartbeat()
        logger.info("✅ Vector Database (ChromaDB) connection verified successfully.")
    except Exception as e:
        logger.warning(f"⚠️ Vector Database connection warning: {e}")

    logger.info("System startup checks completed.")
    return True
