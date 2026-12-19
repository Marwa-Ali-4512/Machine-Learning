
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# 1. Create Dataset
data = {
    "Hours_Studied": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Previous_Marks": [30, 35, 40, 45, 50, 60, 65, 75, 80, 90],
    "Result": [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]
}

df = pd.DataFrame(data)

print("Dataset:")
print(df)

# 2. Features and Target
X = df[["Hours_Studied", "Previous_Marks"]]
y = df["Result"]

# 3. Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 4. Create Model
model = LogisticRegression()

# 5. Train Model
model.fit(X_train, y_train)

# 6. Make Predictions
predictions = model.predict(X_test)

print("\nActual Results:")
print(y_test.values)

print("\nPredicted Results:")
print(predictions)

# 7. Model Evaluation
print("\nAccuracy:", accuracy_score(y_test, predictions))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))

# 8. Predict New Student Result
new_student = pd.DataFrame({
    "Hours_Studied": [7],
    "Previous_Marks": [70]
})

result = model.predict(new_student)

print("\nNew Student Prediction:")
if result[0] == 1:
    print("Student Passed~")
else:
    print("Student Failed~")

print("\nLogistic Regression Completed Successfully~😁")
