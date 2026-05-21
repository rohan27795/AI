# Deployment Guide

## Local Development

```bash
# Copy .env.example to .env in each service
cp .env.example services/*/env

# Start services
docker-compose up -d

# View logs
docker-compose logs -f
```

## Production

```bash
# Build images
docker-compose build

# Deploy to Kubernetes
kubectl apply -f k8s/
kubectl apply -f infra/deployment/k8s-manifests/

# Monitor
kubectl logs -f deployment/auth-service
```

## Environment Variables

All services require:
- OPENAI_API_KEY
- POSTGRES_URL
- REDIS_URL
- KAFKA_BROKER
- PINECONE_API_KEY (ai-service)
- TWILIO_* (notification-service)
- JWT_SECRET (auth-service)