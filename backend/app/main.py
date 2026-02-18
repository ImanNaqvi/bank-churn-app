from fastapi import FastAPI
from pydantic import BaseModel
from app.model import predict_churn

app = FastAPI(title="Bank Churn Prediction API")

class ChurnRequest(BaseModel):
    CreditScore: int
    Geography: str
    Gender: str
    Age: int
    Tenure: int
    Balance: float
    Num_Of_Products: int
    Has_Credit_Card: int
    Is_Active_Member: int
    Estimated_Salary: float

@app.get("/")
def root():
    return {"message": "Welcome to the Bank Churn Prediction API"}

@app.post("/predict")
def predict(req: ChurnRequest):
    # Map API keys to your dataset column names (with spaces)
    features = {
        "CreditScore": req.CreditScore,
        "Geography": req.Geography,
        "Gender": req.Gender,
        "Age": req.Age,
        "Tenure": req.Tenure,
        "Balance": req.Balance,
        "Num Of Products": req.Num_Of_Products,
        "Has Credit Card": req.Has_Credit_Card,
        "Is Active Member": req.Is_Active_Member,
        "Estimated Salary": req.Estimated_Salary,
    }

    prediction = predict_churn(features)
    return {"churn": prediction}

