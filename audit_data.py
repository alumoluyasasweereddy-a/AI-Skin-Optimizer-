import pandas as pd

# Load your existing data
df = pd.read_csv("data/skin_data.csv")

# See exactly how many '0' (Low Risk) vs '1' (High Risk) you have
print("--- Data Distribution ---")
print(df['breakout'].value_counts())