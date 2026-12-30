import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.DataFrame({
    "Hours": [1, 2, 3, 4, 5],
    "Attendance": [60, 65, 70, 80, 90],
    "Marks": [30, 40, 50, 70, 85]
})

X = df[["Hours", "Attendance"]]
y = df["Marks"]

model = LinearRegression()
model.fit(X, y)

print("Prediction:", model.predict([[6, 95]]))