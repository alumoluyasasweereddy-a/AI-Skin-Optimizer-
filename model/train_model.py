import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

data = pd.read_csv("data/skin_data.csv")
X = data[['sleep', 'stress', 'water', 'diet', 'humidity', 'temp', 'aqi']]
y = data["breakout"]

model = RandomForestClassifier()
model.fit(X, y)

os.makedirs('model', exist_ok=True)
joblib.dump(model, 'model/skin_model.pkl')
print("Model saved to model/skin_model.pkl")