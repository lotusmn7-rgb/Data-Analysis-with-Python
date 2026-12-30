import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.DataFrame({
    "Hours": [1, 2, 3, 4, 5],
    "Marks": [20, 40, 50, 65, 80]
})

X = df[["Hours"]]
y = df["Marks"]

model = LinearRegression()
model.fit(X, y)

prediction = model.predict([[6]])

print("Predicted Marks:", prediction[0])
print("Coefficient:", model.coef_)
print("Intercept:", model.intercept_)