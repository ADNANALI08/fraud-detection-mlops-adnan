# Real-Time Fraud Detection System - MLOps

**Student:** Adnan Ali
**SAP ID:** 70148007
**Course:** Machine Learning Operations (MLOps)

## Architecture
User/Client -> FastAPI -> Random Forest ML Model <-> MLflow -> Docker -> Kubernetes (ReplicaSet) <- Terraform <- Jenkins CI/CD <- GitHub <- Prometheus -> Grafana

## Dataset
Real Kaggle Credit Card Fraud Detection Dataset - 284,807 real transactions, 492 fraud cases

## Tech Stack
- ML Model: Random Forest + SMOTE (Scikit-learn)
- Experiment Tracking: MLflow
- API: FastAPI + Uvicorn
- Containerization: Docker
- Orchestration: Kubernetes + ReplicaSet
- IaC: Terraform
- Monitoring: Prometheus + Grafana