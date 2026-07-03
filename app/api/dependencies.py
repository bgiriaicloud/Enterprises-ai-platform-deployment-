import logging
from typing import AsyncGenerator
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.postgres import SessionLocal
from app.database.redis import redis_client
from app.utils.config import settings
from app.schemas.response import UserSchema

logger = logging.getLogger(__name__)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/token")

async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    """Yield database session with context lifecycle automatic cleanup."""
    async with SessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception as e:
            await session.rollback()
            logger.error(f"Database transaction error: {e}")
            raise e
        finally:
            await session.close()

async def get_redis():
    """Retrieve standard thread-safe Redis cache instance."""
    return redis_client

async def get_current_user(token: str = Depends(oauth2_scheme)) -> UserSchema:
    """Validate JWT token credentials and yield authorized principal schema."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
        user_id: str = payload.get("sub")
        role: str = payload.get("role", "user")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
        
    return UserSchema(id=user_id, email=user_id, role=role, is_active=True)
