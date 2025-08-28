# FastAPI_Metrics_Monitor

# FastAPI Metrics Monitor

A **production-ready observability stack** for monitoring a FastAPI application using **Prometheus, Grafana, Loki, Tempo, Promtail, and OpenTelemetry**. This project demonstrates **end-to-end monitoring, logging, and tracing** with a clean architecture, containerized deployment, and customizable dashboards.

---

## Table of Contents

* [ Features](#-features)
* [ Tech Stack](#️-tech-stack)
* [ Project Structure](#-project-structure)
* [ Setup & Installation](#-setup--installation)
* [ Dashboards](#-dashboards)
* [ How It Works](#-how-it-works)
* [ Demo Flow](#-demo-flow)
* [ Future Improvements](#-future-improvements)

---

##  Features

✅ **FastAPI app** instrumented with Prometheus metrics
✅ **Grafana dashboards** for metrics visualization
✅ **Loki + Promtail** for centralized log collection
✅ **Tempo + OpenTelemetry** for distributed tracing
✅ **Docker Compose** for one-command deployment
✅ **Custom Prometheus alerts** (request size, latency, errors, etc.)
✅ **Clean README & structured codebase** for recruiters and contributors

---

##  Tech Stack

* **Backend**: [FastAPI](https://fastapi.tiangolo.com/)
* **Metrics**: [Prometheus](https://prometheus.io/) + [prometheus-fastapi-instrumentator](https://github.com/trallnag/prometheus-fastapi-instrumentator)
* **Logging**: [Grafana Loki](https://grafana.com/oss/loki/) + [Promtail](https://grafana.com/docs/loki/latest/clients/promtail/)
* **Tracing**: [Grafana Tempo](https://grafana.com/oss/tempo/) + [OpenTelemetry](https://opentelemetry.io/)
* **Visualization**: [Grafana](https://grafana.com/)
* **Containerization**: [Docker](https://www.docker.com/) + Docker Compose

---

## 📂 Project Structure

```
FastAPI_Metrics_Monitor/
│── app/                 # FastAPI application code
│   ├── main.py
│   ├── ...
│── config/              # Config files for Prometheus, Loki, Tempo
│   ├── prometheus.yaml
│   ├── loki.yaml
│   ├── tempo.yaml
│── docker-compose.yml   # Service orchestration
│── promtail-config.yaml # Promtail configuration
│── requirements.txt     # Python dependencies
│── README.md            # This file
```

---

##  Setup & Installation

### 1️ Clone the Repository

```bash
git clone https://github.com/medhab379/FastAPI_Metrics_Monitor.git
cd FastAPI_Metrics_Monitor
```

### 2️ Start Services with Docker

```bash
docker compose up -d
```

### 3️ Run FastAPI App

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### 4 Access the Tools

* **FastAPI** → [http://localhost:8000](http://localhost:8000)
* **FastAPI Docs** → [http://localhost:8000/docs](http://localhost:8000/docs)
* **Prometheus** → [http://localhost:9090](http://localhost:9090)
* **Grafana** → [http://localhost:3000](http://localhost:3000) (default: `admin/admin`)
* **Loki Logs** → [http://localhost:3100](http://localhost:3100)
* **Tempo Traces** → [http://localhost:3200](http://localhost:3200)

---

##  Dashboards

Grafana includes the following dashboards:

*  **API Metrics Dashboard** – latency, request count, error rate
*  **Loki Log Dashboard** – structured FastAPI logs
*  **Tempo Tracing Dashboard** – distributed request traces

---

##  How It Works

1. **FastAPI app** → generates requests and exposes `/metrics`.
2. **Prometheus** → scrapes metrics from FastAPI.
3. **Grafana** → visualizes metrics, logs, and traces.
4. **Promtail** → ships FastAPI logs to **Loki**.
5. **OpenTelemetry SDK** → sends traces to **Tempo**.

---

##  Demo Flow

When showing this project in an interview/demo, you can follow this order:

1. Open repo → walk through folder structure & README.
2. Start **Docker services + FastAPI app**.
3. Open **Prometheus** → show metrics scraping.
4. Open **Grafana dashboards** → explain API metrics & request visualization.
5. Trigger API requests → show logs in **Loki**.
6. Open **Tempo traces** → demonstrate distributed tracing.

---

## 📌 Future Improvements

*  Add **alerting rules** in Prometheus
*  Push metrics to **Grafana Cloud**
*  Add authentication & RBAC for Grafana dashboards
*  Kubernetes deployment version

---



