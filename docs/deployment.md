# Enterprise Multi-Agent AI Platform - Deployment Guide

This guide provides operational runbooks to package, deploy, and scale the Enterprise AI Platform in local and production environments.

---

## Local Development Deployment

The simplest way to spin up the entire microservice ecosystem locally is using **Docker Compose**.

### 1. Build and Run Ecosystem Containers
From the project root directory, execute:
```bash
# Copy and populate environment variables
cp .env.example .env

# Build and start all services (FastAPI, Redis, Postgres, ChromaDB)
docker-compose up --build -d
```

### 2. Verify Run Status
Check the status of running containers:
```bash
docker-compose ps
```

The gateway API is available on `http://localhost:8000` with interactive Swagger docs accessible via `http://localhost:8000/docs`.

---

## Kubernetes Production Deployment

To deploy in a highly-available, fault-tolerant Kubernetes cluster:

### Option A: Using Vanilla Manifests
Apply the resources sequentially:
```bash
# Create isolated namespace
kubectl apply -f deployments/kubernetes/namespace.yaml

# Apply configurations (secrets should be created first)
kubectl apply -f deployments/kubernetes/configmap.yaml
kubectl apply -f deployments/kubernetes/deployment.yaml
kubectl apply -f deployments/kubernetes/service.yaml
kubectl apply -f deployments/kubernetes/ingress.yaml
kubectl apply -f deployments/kubernetes/hpa.yaml
```

### Option B: Using Helm Chart
Helm dynamically generates and templates all the required Kubernetes resources from a unified values file:
```bash
# Install or upgrade chart from the root directory
helm upgrade --install enterprise-ai ./deployments/helm/enterprise-ai \
  --namespace enterprise-ai \
  --values ./deployments/helm/enterprise-ai/values.yaml
```

---

## Cloud Infrastructure Provisioning (Terraform)

Infrastructure-as-Code directories are provided inside `deployments/terraform/` for AWS, GCP, and Azure.

### AWS (EKS, RDS, ElastiCache, S3)
```bash
cd deployments/terraform/aws
terraform init
terraform plan
terraform apply -auto-approve
```

### GCP (GKE, Cloud SQL, Memorystore, GCS)
```bash
cd deployments/terraform/gcp
terraform init
terraform plan
terraform apply -auto-approve
```

### Azure (AKS, Azure Database, Azure Redis, Blob Storage)
```bash
cd deployments/terraform/azure
terraform init
terraform plan
terraform apply -auto-approve
```

---

## Unified Configuration Parameters (.env / ConfigMap)

| Key Name | Default Value | Description |
|---|---|---|
| `APP_ENV` | `development` | Target execution environment (development, staging, production) |
| `LOG_LEVEL` | `DEBUG` | Terminal logging verbosity threshold (DEBUG, INFO, WARNING, ERROR) |
| `PORT` | `8000` | Gateway listener port |
| `POSTGRES_URL` | `postgresql+asyncpg://...` | Connection URI string targeting PostgreSQL |
| `REDIS_URL` | `redis://...` | Connection URI string targeting Redis counter/cache |
| `CHROMADB_HOST` | `localhost` | ChromaDB vector cluster hostname address |
| `GEMINI_API_KEY` | `""` | Enterprise API credential key for Google Gemini model routers |
| `ANTHROPIC_API_KEY` | `""` | Enterprise API credential key for Anthropic Claude model routers |
| `OPENAI_API_KEY` | `""` | Enterprise API credential key for OpenAI GPT model routers |
