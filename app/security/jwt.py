import logging
from datetime import datetime, timezone, timedelta
from jose import jwt, JWTError
from app.utils.config import settings

logger = logging.getLogger(__name__)

def encode_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """Generate signed HS256 JWT string."""
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm="HS256")

def decode_access_token(token: str) -> Optional[dict]:
    """Verify and parse JWT token parameters."""
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
        return payload
    except JWTError as e:
        logger.warning(f"JWT signature verification failed: {e}")
        return None
