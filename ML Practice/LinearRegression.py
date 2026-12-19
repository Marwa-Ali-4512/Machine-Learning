
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# 1. Create Dataset
data = {
    "Hours_Studied": [2, 3, 4, 5, 6, 7, 8, 9, 1, 10],
    "Previous_Marks": [40, 45, 50, 55, 60, 65, 70, 80, 35, 90],
    "Final_Marks": [45, 50, 55, 60, 65, 70, 75, 85, 40, 95]
}

df = pd.DataFrame(data)

# 2. Features and Target
X = df[["Hours_Studied", "Previous_Marks"]]
y = df["Final_Marks"]

# 3. Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 4. Create Model
model = LinearRegression()

# 5. Train Model
model.fit(X_train, y_train)

# 6. Make Predictions
predictions = model.predict(X_test)

print("Actual Marks:")
print(y_test.values)

print("\nPredicted Marks:")
print(predictions)

# 7. Model Evaluation
print("\nModel Evaluation:")
print("MAE:", mean_absolute_error(y_test, predictions))
print("MSE:", mean_squared_error(y_test, predictions))
print("R2 Score:", r2_score(y_test, predictions))

# 8. Model Coefficients
print("\nModel Coefficients:")
print(model.coef_)

print("\nModel Intercept:")
print(model.intercept_)

# 9. Visualization
plt.scatter(y_test, predictions)
plt.xlabel("Actual Marks")
plt.ylabel("Predicted Marks")
plt.title("Actual vs Predicted Marks")
plt.show()

print("\nLinear Regression Completed Successfully~")
