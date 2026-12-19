from sklearn.metrics import precision_score

actual = [1, 0, 1, 1, 0, 1, 0, 0, 1, 1]

predicted = [1, 0, 1, 0, 0, 1, 1, 0, 1, 1]

precision = precision_score(actual, predicted)

print("Precision:", precision)