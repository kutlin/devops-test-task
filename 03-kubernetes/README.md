# Kubernetes — DevOps Test Application

## 1. Описание

Развёртывание тестового FastAPI-приложения в локальном Kubernetes-кластере Minikube.

Используемый Docker-образ: `erwacht/devops-test-app:1.0`

Приложение предоставляет:
- `/` — информацию о hostname, IP-адресе и авторе;
- `/health` — проверку состояния приложения.

## 2. Используемые технологии

- Kubernetes
- Minikube
- kubectl
- Docker Desktop
- Nginx Ingress Controller
- Docker Hub

## 3. Структура проекта

```text
03-kubernetes/
├── namespace.yaml
├── configmap.yaml
├── deployment.yaml
├── service.yaml
├── ingress.yaml
└── README.md
```

## 4. Архитектура

Приложение развёрнуто в отдельном namespace `devops-app`.

Используются следующие Kubernetes-ресурсы:

- Namespace — отдельное пространство имён.
- ConfigMap — хранение переменной окружения `AUTHOR`.
- Deployment — управление тремя репликами приложения.
- Service — ClusterIP для внутреннего доступа и балансировки запросов между Pod'ами.
- Ingress — маршрутизация HTTP-запросов через Nginx Ingress Controller.

## 5. Развёртывание

### Запуск Minikube

```bash
minikube start --driver=docker
```

### Установка Ingress Controller

```bash
minikube addons enable ingress
```

### Применение манифестов

Из директории `03-kubernetes`:

```bash
kubectl apply -f namespace.yaml
kubectl apply -f configmap.yaml
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
kubectl apply -f ingress.yaml
```

## 6. Проверка

Проверка узлов Kubernetes:

```bash
kubectl get nodes
```

Проверка ресурсов приложения:

```bash
kubectl get all -n devops-app
```

Проверка Ingress:

```bash
kubectl get ingress -n devops-app
```

Проверка ConfigMap:

```bash
kubectl get configmap -n devops-app
```

Проверка EndpointSlice:

```bash
kubectl get endpointslice -n devops-app
```

## 7. Доступ к приложению

В данной конфигурации Minikube работает через Docker Desktop и WSL2.

Для локальной проверки Ingress используется port-forward:

```bash
kubectl port-forward -n ingress-nginx deployment/ingress-nginx-controller 8081:80
```

После запуска команды в другом терминале Windows PowerShell:

```powershell
curl.exe -H "Host: devops-app.local" http://localhost:8081/
```

Проверка health endpoint:

```powershell
curl.exe -H "Host: devops-app.local" http://localhost:8081/health
```

Также можно проверить Service напрямую:

```bash
kubectl port-forward -n devops-app svc/devops-test-app 8080:80
```

```powershell
curl.exe http://localhost:8080/
curl.exe http://localhost:8080/health
```

## 8. Результат

Успешно развёрнуто приложение в Kubernetes:

- 3 реплики приложения находятся в состоянии Running.
- Deployment имеет статус 3/3 Ready.
- Service ClusterIP успешно обнаруживает все три Pod'а.
- ConfigMap передаёт переменную AUTHOR.
- Readiness и liveness probes проверяют endpoint `/health`.
- Nginx Ingress Controller маршрутизирует запросы к приложению.
- Проверки `/` и `/health` через Ingress возвращают HTTP 200 OK.

## 9. Удаление ресурсов

Удалить приложение:

```bash
kubectl delete namespace devops-app
```

Остановить Minikube:

```bash
minikube stop
```

Удалить локальный кластер:

```bash
minikube delete
```