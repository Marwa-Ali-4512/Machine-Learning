from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

X = [[10], [20], [30], [40], [50],
     [60], [70], [80], [90], [100]]

y = [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

print("Training Data:")
print(X_train)

print("Testing Data:")
print(X_test)