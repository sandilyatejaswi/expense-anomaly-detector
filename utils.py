import joblib
import numpy as np

model = joblib.load("model.pkl")
categories = joblib.load("categories.pkl")

def predict_expense(amount, category):
    if category not in categories:
        return "Unknown category"

    cat_code = list(categories).index(category)
    data = np.array([[amount, cat_code]])

    result = model.predict(data)

    if result[0] == -1:
        return "Anomaly Detected (Suspicious Expense)"
    else:
        return "✅ Normal Expense"