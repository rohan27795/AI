# Monitoring Setup

## Prometheus
- Scrapes metrics from all FastAPI services
- Ports: 9090
- Configuration: infra/prometheus.yml

## Grafana
- Visualize metrics and create dashboards
- Ports: 3001
- Admin password: admin
- Dashboards: infra/grafana/dashboards/

## Start Monitoring Stack

```bash
docker-compose -f infra/docker-compose-monitoring.yml up -d
```

Access Grafana at http://localhost:3001