import logging
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import declarative_base
from app.utils.config import settings

logger = logging.getLogger(__name__)

# Base declarative class
Base = declarative_base()

# Configure async engine with connection pooling parameters matching production setups
db_engine = create_async_engine(
    settings.DATABASE_URL,
    echo=False,
    pool_size=10,
    max_overflow=20,
    pool_recycle=1800,
    pool_pre_ping=True
)

SessionLocal = async_sessionmaker(
    bind=db_engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False
)

logger.info("SQLAlchemy async engine pool initialized successfully.")
