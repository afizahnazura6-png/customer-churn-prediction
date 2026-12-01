
from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib
from pathlib import Path

app = FastAPI(title="Customer Churn Prediction API")

# Memuat model Machine Learning
BASE_DIR = Path(__file__).resolve().parent
model = joblib.load(BASE_DIR / "model.joblib")


# Struktur input data pelanggan
class CustomerData(BaseModel):
    gender: str
    SeniorCitizen: int
    Partner: str
    Dependents: str
    tenure: int
    PhoneService: str
    MultipleLines: str
    InternetService: str
    OnlineSecurity: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    StreamingTV: str
    StreamingMovies: str
    Contract: str
    PaperlessBilling: str
    PaymentMethod: str
    MonthlyCharges: float
    TotalCharges: float


# Endpoint untuk mengecek API
@app.get("/health")
def health():
    return {"status": "API berjalan"}


# Endpoint untuk prediksi churn
@app.post("/predict")
def predict(data: CustomerData):
    input_data = pd.DataFrame([data.model_dump()])

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0]

    return {
        "prediction": prediction,
        "churn_probability": round(float(probability[1]), 4),
        "message": "Pelanggan berpotensi churn"
        if prediction == "Yes"
        else "Pelanggan tidak berpotensi churn"
    }
