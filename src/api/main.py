from fastapi import FastAPI
import joblib
import numpy as np
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Load model
model = joblib.load("model.pkl")

# Input format
class InputData(BaseModel):
    data: List[float]

# Home route
@app.get("/")
def home():
    return {"message": "Fraud Detection API Running"}

# Prediction route
@app.post("/predict")
def predict(input_data: InputData):
    try:
        # Convert input
        data = np.array(input_data.data).reshape(1, -1)

        # Get probability of fraud
        proba = model.predict_proba(data)[0][1]

        # Threshold for fraud decision
        threshold = 0.5
        fraud = int(proba > threshold)

        # Risk classification (IMPORTANT)
        if proba >= 0.8:
            risk = "HIGH"
        elif proba >= 0.4:
            risk = "MEDIUM"
        else:
            risk = "LOW"

        return {
            "fraud": fraud,
            "confidence": float(proba),
            "risk": risk,
            "message": "Fraud" if fraud == 1 else "Safe Transaction"
        }

    except Exception as e:
        return {"error": str(e)}