
import os
import socket

from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI(title="DevOps Test Application")


@app.get("/")
def get_info():
    hostname = socket.gethostname()
    try:
        ip_address = socket.gethostbyname(hostname)
    except socket.gaierror:
        ip_address = "unknown"

    author = os.getenv("AUTHOR", "Unknown")

    return {
        "hostname": hostname,
        "ip_address": ip_address,
        "author": author
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


# Prometheus metrics
Instrumentator().instrument(app).expose(app)
