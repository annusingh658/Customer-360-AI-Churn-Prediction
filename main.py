
import joblib
import pandas as pd

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Customer 360 Churn Prediction API")

model = joblib.load("churn_model.pkl")


class CustomerData(BaseModel):
    age: float
    Recency: float
    Frequency: float
    Monetary: float
    RFM_Score: float


@app.get("/")
def home():
    return {
        "message": "Welcome to Customer 360 Churn Prediction API"
    }


@app.post("/predict")
def predict_churn(customer: CustomerData):

    input_data = pd.DataFrame([{
        "age": customer.age,
        "Recency": customer.Recency,
        "Frequency": customer.Frequency,
        "Monetary": customer.Monetary,
        "RFM_Score": customer.RFM_Score
    }])

    prediction = model.predict(input_data)[0]
    probabilities = model.predict_proba(input_data)[0]

    class_probabilities = {
        str(int(class_label)): float(probability)
        for class_label, probability in zip(model.classes_, probabilities)
    }

    return {
        "predicted_class": int(prediction),
        "class_probabilities": class_probabilities
    }
