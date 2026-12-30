import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("students.csv")

df.groupby("Name")["Marks"].mean().plot(kind="bar")

plt.title("Student Marks")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.show()