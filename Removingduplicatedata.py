import pandas as pd

df = pd.DataFrame({
    "Name": ["Ram", "Sita", "Ram", "Hari"],
    "Marks": [80, 90, 80, 75]
})

df = df.drop_duplicates()

print(df)