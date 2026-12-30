from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

iris = load_iris()

X = iris.data
y = iris.target

model = RandomForestClassifier(random_state=42)
model.fit(X, y)

new_data = [[5.1, 3.5, 1.4, 0.2]]

prediction = model.predict(new_data)

print("Predicted Flower:", iris.target_names[prediction[0]])