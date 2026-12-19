from sklearn.metrics import f1_score

actual = [1, 0, 1, 1, 0, 1, 0, 0, 1, 1]
predicted = [1, 0, 1, 0, 0, 1, 1, 0, 1, 1]

f1 = f1_score(actual, predicted)

print("F1 Score:", f1)