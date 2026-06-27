import pandas as pd
import numpy as np

np.random.seed(42)
rows = 200

sleep = np.random.randint(3, 9, rows)
stress = np.random.randint(1, 10, rows)
water = np.round(np.random.uniform(1, 4, rows), 1)
diet = np.random.randint(1, 10, rows)
humidity = np.random.randint(30, 90, rows)
temp = np.random.randint(20, 40, rows)
aqi = np.random.randint(30, 250, rows)

risk_score = (
    (sleep < 6).astype(int) +
    (stress > 6).astype(int) +
    (water < 2).astype(int) +
    (diet < 5).astype(int) +
    (humidity > 70).astype(int) +
    (aqi > 150).astype(int)
)

breakout = (risk_score >= 3).astype(int)

data = pd.DataFrame({
    "sleep": sleep,
    "stress": stress,
    "water": water,
    "diet": diet,
    "humidity": humidity,
    "temp": temp,
    "aqi": aqi,
    "breakout": breakout
})

data.to_csv("data/skin_data.csv", index=False)
print("Dataset Created Successfully")