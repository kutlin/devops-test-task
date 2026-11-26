# DevOps Test Application

Простое веб-приложение на Python с использованием FastAPI.

## Функциональность

- `/` — возвращает hostname контейнера, IP-адрес и имя автора.
- `/health` — проверка работоспособности приложения.
- Приложение слушает порт `8080`.
- Имя автора задаётся через переменную окружения `AUTHOR`.

## Структура проекта

```text
01-application/
├── app/
│   └── main.py
├── requirements.txt
├── Dockerfile
└── README.md
```

## Сборка Docker-образа

Перейти в директорию `01-application`:

```bash
cd 01-application
```

Собрать образ:

```bash
docker build -t devops-test-app:1.0 .
```

## Запуск приложения

```bash
docker run -d --name devops-test -p 8080:8080 -e AUTHOR="Igor Kutlin" devops-test-app:1.0
```

Приложение будет доступно по адресу:

- http://localhost:8080/
- http://localhost:8080/health

## Публикация образа в Docker Hub

Авторизоваться в Docker Hub:

```bash
docker login
```

Добавить тег с именем Docker Hub пользователя:

```bash
docker tag devops-test-app:1.0 erwacht/devops-test-app:1.0
```

Опубликовать образ:

```bash
docker push erwacht/devops-test-app:1.0
```

## Docker Hub

Репозиторий: https://hub.docker.com/r/erwacht/devops-test-app

## Используемые технологии

- Python 3.12
- FastAPI
- Uvicorn
- Docker