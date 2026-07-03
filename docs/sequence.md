# Enterprise Multi-Agent AI Platform - Sequence Guide

This document captures the transaction flow lifecycle of a multi-agent cooperative graph execution task.

---

## Transaction Lifecycle Sequence

The diagram below tracks how a client request is received, authorized, decomposed into scheduled subtasks, executed asynchronously across multiple agent workers, and validated before completion.

```mermaid
sequenceDiagram
    autonumber
    actor Client as API Client / Browser
    participant API as FastAPI Gateway
    participant Redis as Redis Cache
    participant Supervisor as Supervisor Agent
    participant Manager as Workflow Manager
    participant Graph as Stateful Execution Graph
    participant Dispatcher as Task Dispatcher
    participant Agent as Specialized Agent
    participant DB as Postgres/ChromaDB

    Client->>API: POST /api/v1/agent/execute {prompt} (with JWT Token)
    API->>API: Verify Token & Enforce Rate Limit
    API->>Redis: Lock Workflow State & Initialize Tracking Thread
    API->>Client: 202 Accepted {workflow_id, status: "running"}
    
    rect rgb(20, 20, 30)
        note right of API: Asynchronous Processing Loop Starts
        API->>Manager: Dispatch Async Execution Run
        Manager->>Supervisor: Plan Workflow & Decompose Prompt
        Supervisor->>Manager: Return List of AgentTasks (seq)
        Manager->>Graph: Initialize Graph Nodes & Edges
    end

    loop Graph Execution (State Nodes Loop)
        Graph->>Redis: Load Current State Map
        Graph->>Dispatcher: Dispatch Task (AgentTask, Context)
        
        alt Agent is 'Retrieval'
            Dispatcher->>Agent: Run Retrieval Task
            Agent->>DB: Search Vector Store & PostgreSQL
            DB-->>Agent: Return Document Chunks
            Agent-->>Dispatcher: Synthesized Retreival Payload
        else Agent is 'Code Generation'
            Dispatcher->>Agent: Run Code Generation Task
            Agent-->>Dispatcher: Terraform/K8s Manifest Code
        end

        Dispatcher-->>Graph: Task Result Output Payload
        Graph->>Redis: Commit State Updates & Update Logs
        Graph->>API: Stream Trace progress via WebSocket
    end

    rect rgb(30, 20, 20)
        note right of Graph: Validation & Verification Node
        Graph->>Dispatcher: Dispatch Audit (ValidationAgent)
        Dispatcher->>Agent: Evaluate Security, Compliance & Hallucinations
        Agent-->>Dispatcher: Audit Report (Pass/Fail)
        Dispatcher-->>Graph: Consistently Verified Final State
    end

    Graph->>Redis: Update Status to "completed" & Save Output
    Graph->>API: Emit Completion Event on WebSockets
    Client->>API: GET /api/v1/workflows/{workflow_id}
    API->>Redis: Fetch Finished Workflow Trace Snapshot
    API-->>Client: 200 OK {workflow_id, status: "completed", output, steps}
