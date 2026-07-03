import logging
from typing import str

logger = logging.getLogger(__name__)

def generate_kubernetes_manifest(name: str, port: int) -> str:
    """Generate dynamic Kubernetes deployment/service YAML configs."""
    logger.info(f"Code Generation tool constructing K8s manifest for application '{name}'...")
    return f"""
apiVersion: apps/v1
kind: Deployment
metadata:
  name: {name}-deployment
  namespace: default
spec:
  replicas: 2
  selector:
    matchLabels:
      app: {name}
  template:
    metadata:
      labels:
        app: {name}
    spec:
      containers:
      - name: {name}
        image: {name}:latest
        ports:
        - containerPort: {port}
"""
