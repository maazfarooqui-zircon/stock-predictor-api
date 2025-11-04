# -*- coding: utf-8 -*-
"""
Created on Tue Nov  4 22:22:08 2025

@author: maaz.farooqui
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd

app = FastAPI()

# Allow Flutter app access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development; restrict domain later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Stock Predictor API is running!"}

@app.get("/predict")
def predict():
    # Replace this section with your actual model logic
    # Example: read data, run model, get top 10 predictions
    stocks = ["AAPL", "MSFT", "GOOG", "AMZN", "TSLA", "NVDA", "META", "NFLX", "ADBE", "CRM"]
    scores = [0.94, 0.91, 0.90, 0.88, 0.86, 0.84, 0.83, 0.82, 0.81, 0.80]
    df = pd.DataFrame({"symbol": stocks, "confidence": scores})
    return df.to_dict(orient="records")