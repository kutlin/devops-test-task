# Task 2 — Ansible: Docker и Nginx Load Balancer

## Описание

Автоматизированное развёртывание веб-приложения из задания 1 на VPS с Ubuntu 26.04 LTS с помощью Ansible.

В рамках задания выполняется:
- Установка Docker Engine и Docker Compose v2.
- Запуск трёх экземпляров веб-приложения из Docker Hub.
- Установка и настройка Nginx в качестве балансировщика нагрузки.
- Проверка распределения запросов между контейнерами.

## Архитектура

```text
                  Client
                    |
                    | HTTP :80
                    |
                 Nginx
              Round Robin
                    |
          +---------+---------+
          |         |         |
       app1       app2      app3
       :8081      :8082     :8083
          |         |         |
          +---------+---------+
                    |
              FastAPI :8080
```

Все три контейнера используют один Docker-образ:

`erwacht/devops-test-app:1.0`

Контейнеры доступны на VPS только через localhost. Внешние HTTP-запросы принимает Nginx.

## Используемые технологии

- Ubuntu 26.04 LTS
- Ansible Core 2.20.1
- Docker Engine 29.10.1
- Docker Compose v2
- Nginx
- Python
- FastAPI

## Структура проекта

```text
02-ansible/
├── inventory/
│   └── hosts.ini
├── playbooks/
│   ├── install-docker.yml
│   ├── deploy-app.yml
│   ├── install-nginx.yml
│   └── configure-nginx.yml
├── templates/
│   └── nginx.conf.j2
└── README.md
```

## Требования

Для выполнения проекта необходимы:

- Управляющая машина с Linux и установленным Ansible.
- VPS с Ubuntu 26.04 LTS.
- SSH-доступ к VPS с правами root.
- SSH-ключ для подключения к серверу.
- Доступ VPS к Docker Hub.

## Настройка Inventory

В файле `inventory/hosts.ini` указывается адрес удалённого сервера:

```ini
[vps]
myserver ansible_host=IP_АДРЕС_VPS ansible_user=root ansible_ssh_private_key_file=~/.ssh/id_ed25519
```

Замените `IP_АДРЕС_VPS` на публичный IP своего сервера.

Проверка подключения:

```bash
ansible vps -i inventory/hosts.ini -m ping
```

## Установка Ansible

В Ubuntu необходимо установить Ansible:

```bash
sudo apt update
sudo apt install ansible -y
```

Установка коллекции для управления Docker:

```bash
ansible-galaxy collection install community.docker
```

## Развёртывание

Все команды выполняются из директории `02-ansible/`.

### 1. Установка Docker Engine и Docker Compose v2

```bash
ansible-playbook -i inventory/hosts.ini playbooks/install-docker.yml
```

Playbook устанавливает Docker Engine, Docker CLI, containerd и Docker Compose v2, после чего запускает Docker и добавляет его в автозагрузку.

### 2. Установка Python-зависимости для Docker-модулей Ansible

На удалённом сервере необходима библиотека `requests`:

```bash
ansible vps -i inventory/hosts.ini -b -m apt -a "name=python3-requests state=present"
```

### 3. Запуск трёх экземпляров приложения

```bash
ansible-playbook -i inventory/hosts.ini playbooks/deploy-app.yml
```

Используемый Docker-образ:

`erwacht/devops-test-app:1.0`

Переменная окружения:

`AUTHOR=erwacht`

Контейнеры запускаются со следующими портами:

| Контейнер | Порт хоста | Порт контейнера |
|---|---:|---:|
| app1 | 8081 | 8080 |
| app2 | 8082 | 8080 |
| app3 | 8083 | 8080 |

Порты хоста привязаны к `127.0.0.1`.

### 4. Установка Nginx

```bash
ansible-playbook -i inventory/hosts.ini playbooks/install-nginx.yml
```

### 5. Настройка Nginx

```bash
ansible-playbook -i inventory/hosts.ini playbooks/configure-nginx.yml
```

Nginx принимает HTTP-запросы на порту 80 и передаёт их одному из трёх контейнеров.

## Алгоритм балансировки

Используется алгоритм **Round Robin**.

Nginx последовательно распределяет входящие запросы между доступными серверами из группы `upstream`.

Обоснование выбора:

- Все три экземпляра приложения идентичны.
- Приложение не хранит состояние пользовательских сессий.
- Запросы не требуют сложного распределения по текущей нагрузке.
- Round Robin обеспечивает простое и равномерное распределение запросов.

Данный алгоритм подходит для небольшого stateless-приложения с одинаковыми экземплярами.

## Проверка работоспособности

### Проверка контейнеров

```bash
docker ps
```

### Проверка отдельных экземпляров

```bash
curl http://127.0.0.1:8081/
curl http://127.0.0.1:8082/
curl http://127.0.0.1:8083/
```

### Проверка Nginx

```bash
systemctl status nginx
```

Проверка конфигурации:

```bash
nginx -t
```

### Проверка балансировки

```bash
for i in {1..9}; do
  curl -s http://127.0.0.1/
  echo
done
```

В ответах должны встречаться три разных hostname контейнеров.

При проверке девяти последовательных запросов каждый контейнер получил по три запроса.

### Проверка из внешней сети

```bash
curl http://IP_АДРЕС_VPS/
```

Для внешнего доступа необходимо разрешить входящие соединения на TCP-порт 80 в firewall и панели управления VPS.

## Docker Hub

Используемый публичный образ:

https://hub.docker.com/r/erwacht/devops-test-app

## Результат

В результате выполнения задания:

- Настроено автоматическое развёртывание Docker через Ansible.
- Запущены три экземпляра FastAPI-приложения.
- Установлен и настроен Nginx.
- Реализована балансировка Round Robin.
- Проверена работоспособность всех трёх контейнеров и распределение запросов между ними.