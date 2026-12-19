from sklearn.metrics import roc_auc_score

actual = [1, 0, 1, 1, 0, 1, 0, 0, 1, 1]

probabilities = [0.9, 0.2, 0.8, 0.4, 0.3,
                 0.85, 0.7, 0.1, 0.95, 0.75]

roc = roc_auc_score(actual, probabilities)

print("ROC-AUC Score:", roc)