import pandas as pd

df = pd.DataFrame({
    "Name": ["ram", "sita", "hari"],
    "Marks": [80, 90, 75]
})

df["Name"] = df["Name"].str.title()
df["Grade"] = df["Marks"].apply(
    lambda x: "A" if x >= 80 else "B"
)

print(df)