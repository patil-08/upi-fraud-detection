import pandas as pd
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
import joblib

df = pd.read_csv("data/processed.csv")

X = df.drop("Class", axis=1)
y = df["Class"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = XGBClassifier(scale_pos_weight=1000, max_depth=6, n_estimators=200)
model.fit(X_train, y_train)

joblib.dump(model, "model.pkl")

print("Model trained and saved")