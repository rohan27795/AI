# Deployment Guide

## Docker

Build and run with docker-compose:
```bash
docker-compose up -d
```

## Kubernetes

1. Build images:
```bash
docker build -t auth-service:latest ./services/auth-service
docker build -t ai-service:latest ./services/ai-service
# ... etc
docker push <registry>/auth-service:latest
```

2. Apply manifests:
```bash
kubectl apply -f k8s/
kubectl apply -f infra/deployment/k8s-manifests/
```

## CI/CD

GitHub Actions workflow defined in .github/workflows/ci.yml
- Runs tests
- Builds Docker images
- Deploys to Kubernetes