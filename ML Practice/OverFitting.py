from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

X = [[i] for i in range(1, 21)]
y = [0 if i <= 10 else 1 for i in range(1, 21)]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

model = DecisionTreeClassifier()
model.fit(X_train, y_train)

train_prediction = model.predict(X_train)
test_prediction = model.predict(X_test)

print("Training Accuracy:", accuracy_score(y_train, train_prediction))
print("Testing Accuracy:", accuracy_score(y_test, test_prediction))