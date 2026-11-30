import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import train_test_split

data = pd.read_csv("CAR DETAILS FROM CAR DEKHO.csv")

print(data.to_string())
print(data.head(10))
print(data.info())

print("Shape:", data.shape)

data = data.dropna()
print("After dropna:", data.shape)

outputCol = (
    "Selling_Price" if "Selling_Price" in data.columns else "selling_price"
)

features = data.drop(columns=[outputCol])
for name_col in ["Car_Name", "name"]:
  if name_col in features.columns:
    features = features.drop(columns=[name_col])

x = pd.get_dummies(features, drop_first=True, dtype=float)
y = data.loc[:, outputCol]

x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.30, random_state=43
)
print("x_train shape:", x_train.shape)
print("x_test shape:", x_test.shape)
print("y_train shape:", y_train.shape)
print("y_test shape:", y_test.shape)

lr = LinearRegression()
lr.fit(x_train, y_train)
print("Coefficients:", lr.coef_)
print("Intercept:", lr.intercept_)

predicted_value = lr.predict(x_test)
print(predicted_value)

cost = mean_squared_error(y_test, predicted_value)
rmse = cost**0.5
print("\n=== Model Error ===")
print("Mean Squared Error (cost):", cost)
print("Root Mean Squared Error (RMSE):", rmse)