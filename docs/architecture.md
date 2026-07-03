# Enterprise Multi-Agent AI Platform - Architecture Guide

This document details the high-level system architecture, structural design principles, and data flow of the Enterprise Multi-Agent AI Platform.

---

## Technical Architecture Overview

The platform uses a stateful, microservices-oriented multi-agent architecture built on top of high-performance modern web framework foundations (FastAPI) and coordinated stateful execution graphs.

```mermaid
graph TD
    Client[Client Browser/API] -->|HTTPS/WSS| WebGateway[FastAPI Web Gateway]
    
    subgraph FastAPI Web Gateway
        Router[API Routes /auth, /agent]
        Auth[OAuth2/JWT Auth]
        Telemetry[Structured Logs & OTLP Traces]
        RateLimiter[Redis Rate Limiter]
        
        Router --> Auth
        Router --> Telemetry
        Router --> RateLimiter
    end

    WebGateway -->|Dispatch Async| Supervisor[Supervisor Agent]

    subgraph Orchestration Engine
        Supervisor -->|Plan & Decompose| StateManager[State Manager]
        StateManager -->|Get/Set State| Cache[Redis Cache]
        
        WorkflowManager[Workflow Manager] -->|Evaluate Nodes| Graph[Stateful LangGraph Execution]
        Graph -->|Node Execution| Dispatcher[Task Dispatcher]
    end

    subgraph Specialized Cooperative Agents
        Dispatcher --> Planner[Planner Agent]
        Dispatcher --> Research[Research Agent]
        Dispatcher --> Retrieval[Retrieval Agent]
        Dispatcher --> Analysis[Analysis Agent]
        Dispatcher --> CodeGen[Code Generation Agent]
        Dispatcher --> Validation[Validation Agent]
    end

    subgraph Shared Platform Foundations
        Research --> WebSearch[Web/GitHub Search Connectors]
        Retrieval --> VectorDB[ChromaDB Vector Store]
        Retrieval --> PostgreSQL[(PostgreSQL DB)]
        Retrieval --> S3[(AWS S3 Artifact Store)]
        Validation --> Guardrails[Safety / Hallucination Checks]
    end
```

---

## Structural Components

### 1. Web Gateway Layer
Built using **FastAPI** to achieve high concurrency and sub-millisecond execution overhead.
- **Authentication**: JWT validation using `jose` on HS256-signed tokens with role-based access control (RBAC).
- **Rate Limiting**: Sliding-window counter implemented natively using Redis caches.
- **WebSocket Gateway**: Dedicated channel for real-time task progression telemetry streaming directly to administrative clients.

### 2. Orchestration Engine
- **Supervisor Agent**: Utilizes `gemini-1.5-pro` to logically decompose complex prompts into execution packets (`AgentTask`).
- **Stateful execution graph**: Implements a modular LangGraph-style execution machine, where each specialized agent represents a vertex node and transitions are determined by conditional router edges.
- **State Manager**: Guarantees consistency across parallel execution paths using transactional Redis locks with memory backups.

### 3. Specialized Cooperative Agents
The platform contains highly tailored, independent agents that inherit from a standard abstract `BaseAgent`:
- **Planner Agent**: Performs query refinement, architecture drafting, and setting sub-goals.
- **Research Agent**: Collects public data through integrated Web, GitHub, and OpenAPI crawlers.
- **Retrieval Agent**: Connects to the primary organization corpus using ChromaDB and hybrid keyword-semantic retrievers.
- **Analysis Agent**: Executes Python Pandas/Polars operations to clean and query data frames.
- **Code Generation Agent**: Automatically builds deployable modules, Terraform scripts, and unit tests.
- **Validation Agent**: Audits structural security, license compliance, and LLM hallucination rate using evaluation prompts.

### 4. Memory & RAG Layer
- **Multi-tiered Memory**: Combines short-term thread-level conversation cache with long-term vector-backed episodic memory.
- **Hybrid Retrieval**: Integrates Postgres Full-Text Search with ChromaDB semantic search, applying Cohere/BGE rerankers to maximize retrieval accuracy.
