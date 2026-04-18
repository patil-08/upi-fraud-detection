print("STARTING SCRIPT")

import pandas as pd
from sklearn.preprocessing import StandardScaler

print("Reading file...")
df = pd.read_csv("data/creditcard.csv")

print("File loaded successfully")

scaler = StandardScaler()
df["Amount"] = scaler.fit_transform(df[["Amount"]])

df.to_csv("data/processed.csv", index=False)

print("Feature engineering done")