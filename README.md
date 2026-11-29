# DevOps Test Assignment

A four-part DevOps project covering application containerization, infrastructure automation, Kubernetes, CI/CD and observability.

## Architecture

- FastAPI
- Docker
- Ansible
- Nginx
- Kubernetes (Minikube)
- GitHub Actions
- Docker Hub
- Prometheus
- Grafana
- Alertmanager

## Repository structure

- `.github/workflows/` — CI pipeline
- `01-application/` — FastAPI application and Dockerfile
- `02-ansible/` — server configuration and deployment automation
- `03-kubernetes/` — Kubernetes manifests
- `04-cicd-observability/` — monitoring, alerting and dashboard

## Part 1 — Application

FastAPI application:

- `/` — hostname, IP address and AUTHOR
- `/health` — health check
- `/metrics` — Prometheus metrics

Docker Hub:

https://hub.docker.com/r/erwacht/devops-test-app

Run:

```bash
docker run -d -p 8080:8080 -e AUTHOR=erwacht erwacht/devops-test-app:latest
```
## Part 2 — Ansible
Automated deployment and configuration:
- Docker Engine and Docker Compose
- Nginx installation and configuration
- Three application containers
- Nginx reverse proxy and load balancing
Directory: `02-ansible/`
## Part 3 — Kubernetes
Deployment to Minikube:
- Dedicated namespace
- Three application replicas
- ConfigMap
- ClusterIP Service
- Ingress
- Readiness and liveness probes
- Resource requests and limits
- ServiceMonitor
Directory: `03-kubernetes/`
## Part 4 — CI/CD and Observability
### CI/CD
GitHub Actions:
- Docker image build
- latest and commit SHA tags
- Push to Docker Hub
- Kubernetes manifest validation using Kubeconform
Workflow: .github/workflows/ci.yml
### Monitoring
Installed using Helm and kube-prometheus-stack:
- Prometheus
- Grafana
- Alertmanager
- Node Exporter
- Kube State Metrics
### Alerting
PrometheusRule defines DevOpsTestAppDown, triggered when an application monitoring target is unavailable for more than one minute.
### Grafana dashboard
Dashboard: DevOps Test Application
- Traffic — requests per second
- Latency — P95 response time
- Errors — HTTP 5xx rate
- CPU usage
- Memory usage
Dashboard export: `04-cicd-observability/devops-test-app-dashboard.json`
### Monitoring installation
```
helm install monitoring prometheus-community/kube-prometheus-stack \
  --namespace monitoring \
  --create-namespace \
  --set prometheus.prometheusSpec.retention=2d
```

### Access

Prometheus:
```bash
kubectl port-forward -n monitoring svc/monitoring-kube-prometheus-prometheus 9090:9090
```

Grafana:
```bash
kubectl port-forward -n monitoring svc/monitoring-grafana 3000:80
```

- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000
Technologies
Linux, Python, FastAPI, Docker, Ansible, Nginx, Kubernetes, Minikube, Helm, GitHub Actions, Prometheus, Grafana, Alertmanager, YAML, Git.
