import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

def train_model():
    df = pd.read_csv("expenses.csv")

    # Convert category to numbers
    df["category_code"] = df["category"].astype("category").cat.codes

    X = df[["amount", "category_code"]]

    model = IsolationForest(contamination=0.2, random_state=42)
    model.fit(X)

    joblib.dump(model, "model.pkl")
    joblib.dump(df["category"].astype("category").cat.categories, "categories.pkl")

    print("Model trained and saved!")