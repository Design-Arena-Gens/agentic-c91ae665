# Decentralized Energy Forecasting

End-to-end platform for real-time, decentralized energy forecasting with blockchain notarization, built with LSTM-based inference, Spark Streaming, FastAPI microservices, and a React/Tailwind analytics dashboard.

## System Overview

- **Streaming ingestion** — Kafka topics carry energy and weather telemetry into Spark Structured Streaming for windowed feature engineering.
- **AI microservices** — FastAPI serves LSTM inference, REST, and WebSocket APIs backed by MongoDB.
- **Blockchain auditability** — Forecast hashes notarized on Ethereum/Hyperledger via a ForecastRegistry smart contract.
- **Frontend experience** — Next.js dashboard delivers live forecasts, analytics, and MetaMask wallet verification.
- **DevOps pipeline** — Docker images, Kubernetes manifests, and GitHub Actions CI/CD automate deployment; Vercel hosts the web app.

Architecture artifacts live in `architecture/`.

## Repository Layout

```
architecture/      # Diagrams & documentation
backend/           # FastAPI microservices + LSTM registry
spark_pipeline/    # Spark Structured Streaming job
blockchain/        # Solidity contract and Hardhat tooling
frontend/          # Next.js + Tailwind dashboard
infra/             # Dockerfiles and Kubernetes manifests
.github/workflows/ # CI automation
```

## Local Development

### Frontend
```bash
cd frontend
npm install
npm run dev
```

### Backend
```bash
cd backend
poetry install
poetry run uvicorn app.main:app --reload
```

### Spark Pipeline
```bash
cd spark_pipeline
spark-submit --packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0 main.py
```

### Smart Contract
```bash
cd blockchain
npm install
npx hardhat compile
```

## Testing
- Backend: `cd backend && poetry run pytest`
- Frontend: `cd frontend && npm test`

## Deployment
- Backend & pipeline containers defined under `infra/docker/` with Kubernetes manifests in `infra/k8s/`.
- Frontend ready for Vercel deployment (`npm run build`).
