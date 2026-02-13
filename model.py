import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
import joblib

# Load dataset
data = pd.read_csv("data.csv")

X = data.drop("sdg_score", axis=1)
y = data["sdg_score"]

# Train model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)

# Save model
joblib.dump(model, "sdg_model.pkl")

print("Model trained and saved successfully!")
