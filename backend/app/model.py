import pickle
import pandas as pd

MODEL_PATH = "model.pkl"

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

def predict_churn(features: dict) -> int:
    """
    Takes a dict of feature values and returns predicted class (0 or 1).
    """

    # Convert dictionary into DataFrame (IMPORTANT FIX)
    input_df = pd.DataFrame([features])

    pred = model.predict(input_df)[0]
    return int(pred)

