
import pandas as pd
from sklearn.model_selection import train_test_split

# Create Dataset
data = {
    "Hours_Studied": [2, 3, 4, 5, 6, 7, 8, 9, 1, 10],
    "Previous_Marks": [40, 45, 50, 55, 60, 65, 70, 80, 35, 90],
    "Final_Marks": [45, 50, 55, 60, 65, 70, 75, 85, 40, 95]
}

df = pd.DataFrame(data)

# Features
X = df[["Hours_Studied", "Previous_Marks"]]

# Target
y = df["Final_Marks"]

# Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Display Results
print("Training Data:")
print(X_train)

print("\nTesting Data:")
print(X_test)

print("\nTraining Size:", len(X_train))
print("Testing Size:", len(X_test))

print("\nTrain-Test Split Completed!")
