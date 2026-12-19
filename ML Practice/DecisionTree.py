
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import matplotlib.pyplot as plt

# 1. Create dataset
data = {
    "Hours_Studied": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Previous_Marks": [30, 35, 40, 45, 50, 60, 65, 75, 80, 90],
    "Result": [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]
}

df = pd.DataFrame(data)

# 2. Separate features and target
X = df[["Hours_Studied", "Previous_Marks"]]
y = df["Result"]

# 3. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 4. Create and train model
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

# 5. Make predictions
y_pred = model.predict(X_test)

# 6. Evaluate model
print("Actual Results:", y_test.values)
print("Predicted Results:", y_pred)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("Classification Report:")
print(classification_report(y_test, y_pred, zero_division=0))

# 7. Predict for a new student
new_student = pd.DataFrame({
    "Hours_Studied": [7],
    "Previous_Marks": [70]
})

prediction = model.predict(new_student)

if prediction[0] == 1:
    print("New Student Prediction: Student Passed~")
else:
    print("New Student Prediction: Student Failed~")

# 8. Visualize decision tree
plt.figure(figsize=(12, 7))
plot_tree(
    model,
    feature_names=X.columns,
    class_names=["Failed", "Passed"],
    filled=True
)
plt.title("Decision Tree Classifier")
plt.show()
