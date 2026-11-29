# CI/CD and Observability

## CI/CD

GitHub Actions workflow automates:

- Building the Docker image.
- Tagging the image with `latest` and the commit SHA.
- Pushing images to Docker Hub.
- Validating Kubernetes manifests using Kubeconform.

Docker Hub repository: `erwacht/devops-test-app`

## Monitoring

Monitoring stack is deployed using Helm:

```bash
helm install monitoring prometheus-community/kube-prometheus-stack \
  --namespace monitoring \
  --create-namespace \
  --set prometheus.prometheusSpec.retention=2d


The stack includes:
- Prometheus
- Grafana
- Alertmanager
- Node Exporter
- Kube State Metrics
Application metrics
The application exposes Prometheus metrics at:

/metrics

Prometheus collects metrics from application Pods using the ServiceMonitor resource.
Alerting
PrometheusRule defines the DevOpsTestAppDown alert.

The alert triggers when the application target becomes unavailable for more than one minute.
Grafana dashboard
Dashboard: DevOps Test Application

The dashboard includes:
- Traffic — requests per second.
- Latency — 95th percentile response time.
- Errors — HTTP 5xx rate.
- Saturation — CPU usage.
- Saturation — memory usage.
Dashboard JSON export is stored in:

devops-test-app-dashboard.json
Access
Prometheus:
kubectl port-forward -n monitoring svc/monitoring-kube-prometheus-prometheus 9090:9090


Grafana:
kubectl port-forward -n monitoring svc/monitoring-grafana 3000:80


Prometheus: http://localhost:9090

Grafana: http://localhost:3000
