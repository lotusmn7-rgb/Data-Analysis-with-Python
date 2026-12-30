import pandas as pd

df = pd.read_csv("students.csv")

print("Mean:", df["Marks"].mean())
print("Median:", df["Marks"].median())
print("Mode:", df["Marks"].mode()[0])
print("Maximum:", df["Marks"].max())
print("Minimum:", df["Marks"].min())