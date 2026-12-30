import pandas as pd

df1 = pd.DataFrame({
    "ID": [1, 2, 3],
    "Name": ["Ram", "Sita", "Hari"]
})

df2 = pd.DataFrame({
    "ID": [1, 2, 3],
    "Marks": [80, 90, 75]
})

result = pd.merge(df1, df2, on="ID")

print(result)