# CI/CD Pipeline

## GitHub Actions
Located in `.github/workflows/ci.yml`

### Stages
1. **Test**: Runs pytest for all services
2. **Build**: Builds Docker images
3. **Deploy**: Deploys to Kubernetes

### Manual Trigger
```bash
git push origin main
```