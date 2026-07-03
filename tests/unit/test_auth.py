import pytest
from datetime import timedelta
from jose import jwt
from app.api.authentication import verify_password, get_password_hash, create_access_token
from app.utils.config import settings

def test_password_hashing():
    """Verify that bcrypt hashes generate correctly and verify successfully."""
    password = "SuperSecretPassword123"
    hashed = get_password_hash(password)
    
    assert hashed != password
    assert verify_password(password, hashed) is True
    assert verify_password("wrong_password", hashed) is False

def test_jwt_token_creation_and_decoding():
    """Verify that HS256 tokens are signed and parsed accurately with appropriate claim parameters."""
    data = {"sub": "admin", "role": "admin"}
    token = create_access_token(data=data, expires_delta=timedelta(minutes=10))
    
    assert isinstance(token, str)
    
    # Decode and check claims
    decoded = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
    assert decoded["sub"] == "admin"
    assert decoded["role"] == "admin"
    assert "exp" in decoded
