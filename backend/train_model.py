import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, confusion_matrix

# -------------------------
# 1. Load dataset
# -------------------------
df = pd.read_csv("bank_churn_modelling.csv")

# Drop unnecessary columns
df = df.drop(columns=["CustomerId", "Surname"], errors="ignore")

# -------------------------
# 2. Define target
# -------------------------
X = df.drop("Churn", axis=1)
y = df["Churn"]

# -------------------------
# 3. Categorical columns
# -------------------------
categorical_features = ["Geography", "Gender"]

# -------------------------
# 4. Preprocessing
# -------------------------
preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(drop="first", handle_unknown="ignore"), categorical_features)
    ],
    remainder="passthrough"
)

# -------------------------
# 5. Model Pipeline
# -------------------------
model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(random_state=42))
])

# -------------------------
# 6. Train/Test Split
# -------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# -------------------------
# 7. Train Model
# -------------------------
model.fit(X_train, y_train)

# -------------------------
# 8. Evaluate
# -------------------------
y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

# -------------------------
# 9. Save Model
# -------------------------
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved successfully as model.pkl")

