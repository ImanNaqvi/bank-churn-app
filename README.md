# Bank Churn Prediction App

## How to Run Backend

cd backend
source venv/bin/activate
uvicorn app.main:app --reload

Backend runs at:
http://127.0.0.1:8000

Swagger:
http://127.0.0.1:8000/docs


## How to Run Frontend

cd frontend
source venv/bin/activate
streamlit run app.py

Frontend runs at:
http://localhost:8501


## Example Input

{
  "CreditScore": 650,
  "Geography": "France",
  "Gender": "Male",
  "Age": 40,
  "Tenure": 5,
  "Balance": 50000,
  "Num_Of_Products": 2,
  "Has_Credit_Card": 1,
  "Is_Active_Member": 0,
  "Estimated_Salary": 60000
}


## Example Output

{"churn": 0}

0 = No churn  
1 = Churn


## Assumptions / Preprocessing

- Target column: Churn
- Geography and Gender are OneHotEncoded
- Model: RandomForestClassifier
- Saved model as model.pkl

