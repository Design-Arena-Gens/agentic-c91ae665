# Decentralized Energy Forecasting – Architecture

```mermaid
flowchart LR
    subgraph Edge Devices
        meters[IoT Smart Meters]
        weather[Weather Stations]
    end
    meters -->|Structured Events| kafka[(Kafka Topic: energy.events)]
    weather -->|Weather Streams| kafka
    kafka --> spark[Spark Structured Streaming Cluster]
    spark -->|Feature Aggregates| featureStore[(MongoDB Cluster)]
    spark -->|Normalized Batches| modelTopics[(Kafka Topic: model.inference)]
    modelTopics --> fastapi[FastAPI Microservices]
    featureStore --> fastapi
    fastapi -->|REST/WebSocket| frontend[Next.js Web App]
    fastapi --> chain[Ethereum/Hyperledger Smart Contracts]
    chain --> fastapi
    fastapi --> grafana[(Analytics Workers)]
    subgraph DevOps
        docker[Docker Images]
        registry[(Container Registry)]
        ci[CI/CD Pipeline]
        k8s[Kubernetes Cluster]
    end
    docker --> registry --> ci --> k8s --> fastapi
    docker --> registry --> ci --> k8s --> spark
    frontend --> vercel[Vercel Deployment]
```

## Component Overview
- **Data Producers**: IoT energy meters and weather services emit telemetry via MQTT/HTTP, bridged into Kafka.
- **Kafka**: Acts as durable buffer for high-throughput ingestion, exposing `energy.events` and `weather.events` topics.
- **Spark Structured Streaming**: Performs windowed aggregations, feature engineering, and pushes curated datasets both to MongoDB (feature store) and inference topics.
- **Model Service (FastAPI)**: Hosts the LSTM model, exposes REST for historical analytics, WebSockets for live predictions, and orchestrates blockchain notarization.
- **Blockchain Layer**: Smart contracts record forecast hashes and metadata for auditability using Ethereum-compatible chains or Hyperledger Besu.
- **Frontend (Next.js + Tailwind)**: Delivers landing, analytics dashboard, and wallet-enabled interactions, consuming REST/WebSocket APIs.
- **DevOps Tooling**: Docker images, GitHub Actions CI/CD, Helm charts for Kubernetes, and Vercel for frontend hosting.

## Data Flow
1. Edge devices publish telemetry into Kafka topics.
2. Spark streaming jobs consume events, perform feature extraction, and persist results to MongoDB while placing inference-ready batches on `model.inference`.
3. FastAPI service consumes the inference topic, performs LSTM predictions, and writes forecasts to MongoDB plus blockchain notarization.
4. Frontend reads analytics via REST, subscribes to WebSocket for live updates, and allows wallet-based verification.

## Microservices
- `ingestion-service`: Kafka consumer for raw events and persistence fallback.
- `forecast-service`: FastAPI app hosting inference and analytics APIs.
- `notary-service`: Blockchain interaction microservice, invoked async via Celery/RQ workers.

## Blockchain Workflow
1. Forecast result hashed (SHA-256) with metadata.
2. `notary-service` sends transaction via ethers.js/Infura or Besu RPC.
3. Transaction receipt stored in MongoDB; hash exposed to clients.

## Streaming Pipeline
- Spark reads from Kafka with exactly-once semantics.
- Watermarking ensures late data tolerance.
- Outputs to MongoDB (feature store) and secondary Kafka topic for inference.

## FastAPI Endpoints
- `GET /api/v1/forecasts/latest`
- `GET /api/v1/forecasts/history`
- `POST /api/v1/forecasts/retrain`
- `GET /api/v1/health`
- `WebSocket /ws/forecasts/live`

## Model Inference Flow
- Batch features consumed from `model.inference`.
- Normalize using persisted scaler parameters.
- LSTM model predicts next intervals.
- Results broadcast over WebSocket and persisted with blockchain hash.

## Deployment
- Backend/Spark packaged as Docker images, orchestrated via Kubernetes with Helm charts.
- CI/CD via GitHub Actions handles lint, test, build, and deploy pipelines.
- Frontend deployed via Vercel using production branch auto-publish.
