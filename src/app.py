import os
import joblib
import numpy as np
from fastapi import FastAPI, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import time

app = FastAPI(
    title="Real-Time Fraud Detection API",
    description="MLOps Project — Anas Saleem (SAP: 70150802)",
    version="1.0.0"
)

BASE_DIR    = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH  = os.path.join(BASE_DIR, "models", "fraud_model.joblib")
SCALER_PATH = os.path.join(BASE_DIR, "models", "scaler.joblib")

if not os.path.exists(MODEL_PATH):
    raise RuntimeError(f"Model not found at {MODEL_PATH}. Run src/train.py first.")

model  = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)

TRANSACTION_COUNTER = Counter("total_transactions_processed", "Total transactions")
FRAUD_COUNTER       = Counter("total_fraud_detected", "Total fraud flagged")
LATENCY_HISTOGRAM   = Histogram("prediction_latency_seconds", "Prediction latency")

class TransactionData(BaseModel):
    V1: float;  V2: float;  V3: float;  V4: float;  V5: float
    V6: float;  V7: float;  V8: float;  V9: float;  V10: float
    V11: float; V12: float; V13: float; V14: float; V15: float
    V16: float; V17: float; V18: float; V19: float; V20: float
    V21: float; V22: float; V23: float; V24: float; V25: float
    V26: float; V27: float; V28: float
    amount: float

@app.get("/")
def root():
    return {
        "message": "Real-Time Fraud Detection API",
        "student": "Anas Saleem",
        "sap_id":  "70150802",
        "status":  "running"
    }

@app.get("/health")
@app.get("/health/")
def health():
    return {"status": "healthy", "model_loaded": True}

@app.post("/predict")
def predict(data: TransactionData):
    start = time.time()
    TRANSACTION_COUNTER.inc()
    try:
        features = [getattr(data, f"V{i}") for i in range(1, 29)]
        amount_scaled = scaler.transform([[data.amount]])[0][0]
        features.append(amount_scaled)
        arr = np.array(features).reshape(1, -1)

        prediction  = int(model.predict(arr)[0])
        probability = float(model.predict_proba(arr)[0][1])

        if prediction == 1:
            FRAUD_COUNTER.inc()

        LATENCY_HISTOGRAM.observe(time.time() - start)

        return {
            "is_fraud":          prediction,
            "label":             "Fraudulent" if prediction == 1 else "Legitimate",
            "fraud_probability": round(probability, 4),
            "action":            "FLAG_AND_HOLD" if prediction == 1 else "ALLOW"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
