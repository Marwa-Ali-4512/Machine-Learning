from sklearn.metrics import confusion_matrix

actual = [1, 0, 1, 1, 0, 1, 0, 0, 1, 1]
predicted = [1, 0, 1, 0, 0, 1, 1, 0, 1, 1]

cm = confusion_matrix(actual, predicted)

print("Confusion Matrix:")
print(cm)