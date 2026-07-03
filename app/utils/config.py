import os
from pydantic_settings import BaseSettings, SettingsConfigDict

class PlatformSettings(BaseSettings):
    """Parses and validates environment parameters into strong typed configs."""
    # API configuration
    APP_NAME: str = "Enterprise Agentic AI Platform"
    APP_ENV: str = "development"
    DEBUG: bool = True
    LOG_LEVEL: str = "info"
    
    # Secrets
    SECRET_KEY: str = "default-dummy-secret-key-do-not-use-in-production-1234"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440
    
    # LLMs keys
    GEMINI_API_KEY: str = ""
    OPENAI_API_KEY: str = ""
    S3_ENDPOINT_URL: str = "http://localhost:9000"
    S3_BUCKET_NAME: str = "enterprise-ai-artifacts"
    
    # Database connections
    DATABASE_URL: str = "sqlite+aiosqlite:///file:memdb?mode=memory&cache=shared"
    REDIS_URL: str = ""
    CHROMADB_HOST: str = ""
    CHROMADB_PORT: int = 8000
    
    # Rate Limit
    RATE_LIMIT_TOKENS_PER_MINUTE: int = 60

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = PlatformSettings()
# Force SQLite database URL if running local unit tests in memory
if os.environ.get("TESTING") == "true":
    settings.DATABASE_URL = "sqlite+aiosqlite:///:memory:"
