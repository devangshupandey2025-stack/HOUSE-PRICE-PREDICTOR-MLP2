import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import matplotlib.pyplot as plt

areas = np.array([
    [600],
    [800],
    [1000],
    [1200],
    [1500],
    [1800],
    [2000],
    [2200],
    [2500],
    [3000]
])

prices = np.array([
    30,
    40,
    52,
    60,
    75,
    90,
    100,
    110,
    130,
    160
])

X_train, X_test, y_train, y_test = train_test_split(
    areas,
    prices,
    test_size=0.2,
    random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

actual = y_test
predicted = model.predict(X_test)

mae = mean_absolute_error(actual, predicted)
mse = mean_squared_error(actual, predicted)
rmse = mse ** 0.5
r2 = r2_score(actual, predicted)

print("<-------MODEL METRICS / EVALUATION------->")
print(f"Mean Absolute Error: {mae:.4f}")
print(f"Mean Squared Error: {mse:.4f}")
print(f"Root Mean Squared Error: {rmse:.4f}")
print(f"R² Score: {r2:.4f}")

print()
print("<------MODEL MATHEMATICS----->")
print(f"Slope: {model.coef_[0]:.4f}")
print(f"Intercept: {model.intercept_:.4f}")
print(f"Price = {model.coef_[0]:.4f} × Area + {model.intercept_:.4f}")

print()
print("<------ACTUAL VS PREDICTED------>")
for act, pred in zip(actual, predicted):
    print(f"Actual: {act:>6} | Predicted: {pred:.2f}")

print()
print("<-----MODEL INTERACTIVITY------>")

area = float(input("Enter area in sq ft: "))

min_area = areas.min()
max_area = areas.max()

if area < min_area or area > max_area:
    print("Warning: Prediction is outside training range.")

prediction = model.predict([[area]])

print(f"Predicted Price: {prediction[0]:.2f} lakhs")

line = model.predict(areas)

plt.figure(figsize=(8, 5))

plt.scatter(areas, prices, label="Actual Data")
plt.plot(areas, line, label="Regression Line")

plt.title("House Price Predictor")
plt.xlabel("Area (sq ft)")
plt.ylabel("Price (Lakhs)")

plt.legend()
plt.grid(True)

plt.show()