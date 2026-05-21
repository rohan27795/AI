# Kubernetes Deployment

## Pre-requisites
- Kubernetes cluster
- kubectl configured
- Docker images pushed to registry

## Deployment

```bash
kubectl apply -f k8s/
kubectl apply -f infra/deployment/k8s-manifests/
```

## Secrets
Create secrets from .env files:
```bash
kubectl create secret generic auth-secret --from-literal=jwt-secret=xxx
kubectl create secret generic openai-secret --from-literal=api-key=xxx
# etc.
```

## Monitoring
Apply monitoring stack:
```bash
kubectl apply -f infra/deployment/monitoring/
```