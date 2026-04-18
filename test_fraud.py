import pandas as pd
import json

df = pd.read_csv("data/creditcard.csv")

fraud_row = df[df["Class"] == 1].iloc[0]

fraud_values = fraud_row.drop("Class").values.tolist()

print(json.dumps({"data": fraud_values}, indent=2))