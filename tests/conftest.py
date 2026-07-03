import os
import pytest
import asyncio
from unittest.mock import AsyncMock, MagicMock

# Force testing environment flags
os.environ["TESTING"] = "true"
os.environ["APP_ENV"] = "testing"

from fastapi.testclient import TestClient
from httpx import AsyncClient

@pytest.fixture(scope="session")
def event_loop():
    """Create a persistent session-level event loop."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()

@pytest.fixture(autouse=True)
def mock_redis_and_llm(monkeypatch):
    """Automatically mock outbound network dependency layers (Redis, LLM Gateway)."""
    # 1. Mock Redis Client
    mock_redis = MagicMock()
    mock_redis.get = AsyncMock(return_value=None)
    mock_redis.set = AsyncMock(return_value=True)
    mock_redis.delete = AsyncMock(return_value=True)
    mock_redis.ping = AsyncMock(return_value=True)
    
    monkeypatch.setattr("app.database.redis.redis_client", mock_redis)
    monkeypatch.setattr("app.api.dependencies.redis_client", mock_redis)
    
    # 2. Mock LLM Gateway
    mock_gateway = AsyncMock()
    mock_gateway.generate = AsyncMock(return_value="Mocked LLM generation response content.")
    monkeypatch.setattr("app.llms.gateway.llm_gateway", mock_gateway)
    monkeypatch.setattr("app.supervisor.supervisor_agent.llm_gateway", mock_gateway)

@pytest.fixture
def api_client():
    """Yield a synchronous FastAPI test client."""
    from app.main import app
    with TestClient(app) as client:
        yield client

@pytest.fixture
async def async_api_client():
    """Yield an asynchronous HTTPX test client."""
    from app.main import app
    async with AsyncClient(app=app, base_url="http://test") as client:
        yield client
