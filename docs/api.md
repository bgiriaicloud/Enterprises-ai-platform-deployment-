# Enterprise Multi-Agent AI Platform - API Specifications

This guide document describes the REST and WebSocket API specifications of the Enterprise AI Platform.

---

## Authentication Flow

All endpoints (except `/api/v1/auth/token`) require authorization via a standard Bearer JWT token header.

### 1. Request OAuth2 Token
* **Endpoint**: `POST /api/v1/auth/token`
* **Content-Type**: `application/x-www-form-urlencoded`
* **Request Fields**:
  - `username`: `admin` (or `user`)
  - `password`: `admin123` (or `user123`)

* **Response Example (200 OK)**:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

---

## REST Endpoints

### 2. Microservice Health Check
* **Endpoint**: `GET /api/v1/health`
* **Headers**: None Required
* **Response Example (200 OK)**:
```json
{
  "status": "healthy",
  "message": "All systems nominal."
}
```

### 3. Execute Multi-Agent Graph Workflow
* **Endpoint**: `POST /api/v1/agent/execute`
* **Headers**: `Authorization: Bearer <JWT_TOKEN>`
* **Request JSON Payload**:
```json
{
  "prompt": "Create an automated Terraform script deploying an AWS EKS Cluster inside a clean VPC and run safety checks on the code.",
  "config": {
    "model_name": "gemini-1.5-pro",
    "temperature": 0.2,
    "max_iterations": 10
  }
}
```
* **Response Example (202 Accepted)**:
```json
{
  "workflow_id": "8bfa79f4-a212-40b9-b883-205fb0c91ba2",
  "status": "running",
  "message": "Workflow execution dispatched asynchronously."
}
```

### 4. Fetch Workflow Status Snapshot
* **Endpoint**: `GET /api/v1/workflows/{workflow_id}`
* **Headers**: `Authorization: Bearer <JWT_TOKEN>`
* **Response Example (200 OK)**:
```json
{
  "workflow_id": "8bfa79f4-a212-40b9-b883-205fb0c91ba2",
  "status": "completed",
  "message": "Workflow execution snapshot retrieved successfully.",
  "steps": [
    {
      "node": "planner",
      "status": "success",
      "logs": ["Planner node executed successfully."]
    },
    {
      "node": "research",
      "status": "success",
      "logs": ["Research node executed successfully."]
    },
    {
      "node": "code_generation",
      "status": "success",
      "logs": ["Code Generation node executed successfully."]
    },
    {
      "node": "validation",
      "status": "success",
      "logs": ["Validation node executed successfully."]
    }
  ],
  "output": {
    "status": "success",
    "result": "Validated deployment files generated and securely scanned."
  }
}
```

### 5. Submit Human Approval Decision
* **Endpoint**: `POST /api/v1/workflows/{workflow_id}/approve`
* **Headers**: `Authorization: Bearer <JWT_TOKEN>`
* **Request JSON Payload**:
```json
{
  "approved": true,
  "comments": "Terraform code has been verified. Proceed with cloud deployment execution."
}
```
* **Response Example (200 OK)**:
```json
{
  "status": "success",
  "message": "Manual review checkpoint committed."
}
```

---

## WebSocket Telemetry Gateway

Connect to stream state transitions and real-time execution steps in your browser or application client interface.

* **Endpoint**: `WS /api/v1/ws/{workflow_id}`
* **Authorization**: Passed as a query parameter (e.g., `/ws/{workflow_id}?token=<JWT_TOKEN>`)

### Stream Payload format:
Every time an execution step completes, the websocket broadcasts a telemetry payload:
```json
{
  "event": "node_complete",
  "data": {
    "workflow_id": "8bfa79f4-a212-40b9-b883-205fb0c91ba2",
    "node": "research",
    "status": "success",
    "timestamp": "2026-07-03T17:40:00Z",
    "logs": ["Research node completed.", "Found 4 documents in Google Cloud documentation."]
  }
}
```
