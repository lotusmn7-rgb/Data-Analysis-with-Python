import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Name": ["Ram", "Sita", "Hari"],
    "Age": [20, np.nan, 22],
    "Marks": [80, 90, np.nan]
})

df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

print(df)