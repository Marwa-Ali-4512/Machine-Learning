from sklearn.metrics import recall_score

actual = [1, 0, 1, 1, 0, 1, 0, 0, 1, 1]
predicted = [1, 0, 1, 0, 0, 1, 1, 0, 1, 1]

recall = recall_score(actual, predicted)

print("Recall:", recall)