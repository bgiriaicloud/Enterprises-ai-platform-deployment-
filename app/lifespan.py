import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.startup import run_startup_checks
from app.database.postgres import db_engine
from app.database.redis import redis_client

logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifecycle events manager for database pooling and caching warmup."""
    # Startup actions
    logger.info("Starting up Enterprise Agentic AI Platform...")
    try:
        await run_startup_checks()
    except Exception as e:
        logger.error(f"Startup check failed: {e}")
        
    yield
    
    # Shutdown actions
    logger.info("Shutting down Enterprise Agentic AI Platform...")
    # Close database engine connection pool
    try:
        await db_engine.dispose()
        logger.info("PostgreSQL engine connection pool closed.")
    except Exception as e:
        logger.error(f"Error closing PostgreSQL engine pool: {e}")
        
    # Close Redis client
    try:
        await redis_client.close()
        logger.info("Redis client connection pool closed.")
    except Exception as e:
        logger.error(f"Error closing Redis client: {e}")
        
    logger.info("Graceful shutdown completed successfully.")
