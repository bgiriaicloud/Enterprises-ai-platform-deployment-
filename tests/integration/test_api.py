import pytest
from fastapi import status

def test_health_check_endpoint(api_client):
    """Test public health endpoint returns 200 OK and valid status parameters."""
    response = api_client.get("/api/v1/health")
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["status"] == "healthy"

def test_login_flow_credentials_verification(api_client):
    """Test that correct credentials yield access tokens and incorrect ones block access."""
    # 1. Successful authentication
    success_resp = api_client.post(
        "/api/v1/auth/token",
        data={"username": "admin", "password": "admin123"}
    )
    assert success_resp.status_code == status.HTTP_200_OK
    assert "access_token" in success_resp.json()

    # 2. Blocked authentication
    fail_resp = api_client.post(
        "/api/v1/auth/token",
        data={"username": "admin", "password": "wrong_password"}
    )
    assert fail_resp.status_code == status.HTTP_401_UNAUTHORIZED

def test_unauthorized_endpoints_block_requests(api_client):
    """Test that secured routes block requests that omit valid JWT authorization headers."""
    response = api_client.post(
        "/api/v1/agent/execute",
        json={"prompt": "test instruction"}
    )
    assert response.status_code == status.HTTP_401_UNAUTHORIZED
