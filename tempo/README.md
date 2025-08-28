# FastAPI Metrics & Tracing Monitoring

This project demonstrates an end-to-end **observability stack** for a FastAPI application using **Prometheus**, **Grafana**, **Loki**, **Tempo**, and **Promtail**. It collects metrics, traces, and logs from FastAPI services and visualizes them in Grafana.  

---

## Table of Contents
1. [Project Overview](#project-overview)  
2. [Project Structure](#project-structure)  
3. [Requirements](#requirements)  
4. [Setup & Run](#setup--run)  
5. [Workflow](#workflow)  
6. [Services & Files](#services--files)  
7. [Usage](#usage)  
8. [Additional Notes](#additional-notes)  

---

## Project Overview
- **FastAPI Application**: Provides sample endpoints `/ping` and `/slow`. Metrics and traces are collected automatically.  
- **Prometheus**: Scrapes FastAPI metrics at `/metrics`.  
- **Grafana**: Visualizes metrics, traces, and logs.  
- **Tempo**: Collects and stores distributed traces from FastAPI.  
- **Loki & Promtail**: Collect and visualize application logs in Grafana.  

This project is useful for **observability, monitoring, and tracing of FastAPI applications**.

---

## Project Structure

FastAPI_Metrics_Monitor/
│
├── app/
│ └── main.py # FastAPI app with Prometheus & OpenTelemetry instrumentation
│
├── prometheus/
│ └── prometheus.yml # Prometheus scrape configuration
│
├── loki/
│ └── local-config.yaml # Loki configuration
│
├── promtail-config.yaml # Promtail configuration
├── tempo/
│ └── config.yaml # Tempo configuration
│
├── Dockerfile # Dockerfile for FastAPI app
├── docker-compose.yaml # Docker Compose setup for entire stack
├── requirements.txt # Python dependencies
└── README.md # Project documentation


---

## Requirements
- Docker & Docker Compose  
- Python 3.9 (for local development)  
- Optional: Git (to clone repository)  

---

## Setup & Run

1. Clone the repository
```bash
git clone <repo-url>
cd FastAPI_Metrics_Monitor

**Activate Python virtual environment (optional, for local dev)**
# Windows PowerShell
& .venv/Scripts/Activate.ps1

**3. Build & start docker containers**
docker compose up -d

**4. Check running containers
docker ps

**5. Stop & clean up
docker compose down
docker network prune

**6. Access services

FastAPI: http://localhost:8000

Prometheus: http://localhost:9090

Grafana: http://localhost:3000 (default: admin/admin)

Loki: http://localhost:3100

Tempo: http://localhost:3200

**Workflow**

FastAPI app exposes metrics at /metrics and is instrumented with OpenTelemetry.

Prometheus scrapes metrics every 15 seconds.

Tempo collects traces from FastAPI spans via OTLP gRPC.

Promtail reads logs from local files and sends them to Loki.

Grafana visualizes:

Metrics from Prometheus

Logs from Loki

Traces from Tempo

Users can explore traces using TraceQL in Grafana and view logs correlated to traces.

**Services&ConfigurationFastAPI**

main.py: FastAPI app with two endpoints:

/ping → simple fast response

/slow → slow response to simulate latency

Prometheus instrumentation: via prometheus-fastapi-instrumentator

Tracing instrumentation: via OpenTelemetry (OTLP exporter to Tempo)

**Grafana**

Add data sources:

Prometheus → http://prometheus:9090

Loki → http://loki:3100

Tempo → http://tempo:3200

Loki & Promtail

Promtail reads log files from ./logs and sends to Loki.

Positions file .positions.yaml is created automatically in Promtail folder.

**Tempo

Collects traces from FastAPI via OTLP gRPC (4317).

**Usage
**Access FastAPI endpoints:

curl http://localhost:8000/ping
curl http://localhost:8000/slow

**View metrics in Prometheus:
http://localhost:9090/targets

**Visualize traces & logs in Grafana:
Open Grafana → Explore → Select Tempo for traces
Run {} in TraceQL to fetch all traces
Logs can be explored via Loki data source**




**Important Command**

./promtail/promtail-windows-amd64.exe --config.file promtail-config.yaml #bash

 docker compose down                                                     
>> docker network prune
>> docker compose up
>> 

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
>>

curl http://localhost:8000/ping

