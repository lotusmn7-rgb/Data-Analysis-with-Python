from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.metrics import classification_report

actual = [0, 1, 1, 0, 1, 0]
predicted = [0, 1, 0, 0, 1, 1]

print("Accuracy:", accuracy_score(actual, predicted))
print("Confusion Matrix:")
print(confusion_matrix(actual, predicted))
print("Classification Report:")
print(classification_report(actual, predicted))