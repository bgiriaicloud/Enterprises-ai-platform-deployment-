# Enterprise Agentic AI Platform

A modular, production-grade template repository for building stateful, multi-agent AI applications. Designed for maximum scalability, security, observability, and flexibility, this platform integrates a supervisor agent, cooperative specialized agents, a stateful execution graph (LangGraph-style), model context protocol (MCP) connectors, hybrid RAG pipelines, and a robust LLM routing gateway.

---

## 🏗️ Architecture Design

```
                                  ┌───────────────────────────┐
                                  │   FastAPI Web Gateway     │
                                  └─────────────┬─────────────┘
                                                │
                                                ▼
                                  ┌───────────────────────────┐
                                  │     Supervisor Agent      │
                                  └─────────────┬─────────────┘
                                                │
                        ┌───────────────────────┴───────────────────────┐
                        ▼                                               ▼
            ┌───────────────────────┐                       ┌───────────────────────┐
            │   Execution Graph     │                       │     Shared Memory     │
            │ (Stateful Workflows)  │                       │  (Redis/Vector/S3)    │
            └───────────┬───────────┘                       └───────────────────────┘
                        │
      ┌─────────────────┴───────────────┬───────────────────┐
      ▼                                 ▼                   ▼
┌──────────────┐                  ┌───────────┐       ┌───────────┐
│ Planner Agent│                  │ Res. Agent│       │ Ret. Agent│ ... (and more)
└──────────────┘                  └─────┬─────┘       └─────┬─────┘
                                        │                   │
                                        ▼                   ▼
                                ┌───────────┐       ┌───────────┐
                                │   MCP     │       │   RAG     │
                                │ Gateway   │       │ Engine    │
                                └───────────┘       └───────────┘
```

---

## 📂 Project Directory Structure

The platform uses a layered structure to decouple interfaces, core workflow orchestration, specialized agents, data storage, and observability:

- **`app/api/`**: FastAPI interfaces, WebSocket streaming, OAuth2, RBAC, and rate limiting.
- **`app/supervisor/`**: Orchestration components coordinating workflow dispatching, retries, and human-in-the-loop approvals.
- **`app/agents/`**: Specialized cooperative agents (Planner, Research, Retrieval, Analysis, Code Gen, and Validation) inheriting from `BaseAgent`.
- **`app/graph/`**: A fully decoupled, stateful graph system representing nodes, edges, conditional execution, and multi-agent loops.
- **`app/memory/`**: Unified memory managers supporting short-term thread-specific, long-term cross-session, vector-based memories, and centralized artifact caches.
- **`app/rag/`**: Enterprise-grade retrieval pipelines, combining advanced recursive chunking, dense/sparse embeddings, and cross-encoder rerankers.
- **`app/llms/`**: Central LLM routing gateway featuring fallback mechanisms, latency tracking, and clients for Gemini, Claude, OpenAI, and Llama.
- **`app/mcp/`**: Model Context Protocol (MCP) clients, servers, and native enterprise connectors (Slack, Jira, SQL, Web, Filesystem).
- **`app/database/`**: Configuration interfaces for PostgreSQL (SQLAlchemy), Redis, ChromaDB, and S3 storage.
- **`app/observability/`**: OpenTelemetry integrations, custom Prometheus metrics, JSON structured logging, and performance monitors.

---

## 🚀 Quick Start

### 1. Prerequisites
Ensure you have the following installed:
- Python 3.11+
- Docker and Docker Compose
- GNU Make

### 2. Environment Setup
Clone this template and configure your environment variables:
```bash
cp .env.example .env
```
Fill in the credentials for your database connections and target LLM providers (e.g., `GEMINI_API_KEY`, `OPENAI_API_KEY`).

### 3. Local Deployment
Run the entire platform infrastructure locally:
```bash
make up
```
This spins up PostgreSQL, Redis, ChromaDB, and the FastAPI backend app.

### 4. Interactive API Documentation
Open your browser and navigate to:
- Swagger Documentation: [http://localhost:8000/docs](http://localhost:8000/docs)
- ReDoc: [http://localhost:8000/redoc](http://localhost:8000/redoc)

---

## 🛠️ Development & Automation

This project includes a rich `Makefile` for developer workflow orchestration:
- `make install`: Sets up a local virtual environment and installs dependencies.
- `make test`: Runs the pytest suites.
- `make format`: Formats code with ruff and black.
- `make lint`: Validates code quality and type compliance.

---

## 🔒 Security & Compliance

The platform implements top-tier security controls matching modern enterprise requirements:
- **Authentication**: JWT tokens via OAuth2 Password flow, with secure secret rotation.
- **Authorization**: Granular Role-Based Access Control (RBAC) across endpoints.
- **PII Masking**: Microsoft Presidio integration to sanitize user prompts before LLM dispatch.
- **Guardrails**: Input and output inspection using safety classifiers to block toxic inputs, prompt injections, and hallucinations.
- **Auditing**: Cryptographically hash-chained audit trails tracking critical administrator operations.
