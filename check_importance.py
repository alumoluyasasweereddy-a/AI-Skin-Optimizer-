import pandas as pd
import joblib

# Load your saved model
model = joblib.load('model/skin_model.pkl')
features = ['sleep', 'stress', 'water', 'diet', 'humidity', 'temp', 'aqi']

# Print what the model cares about
importances = model.feature_importances_
for name, importance in zip(features, importances):
    print(f"{name}: {importance:.4f}")