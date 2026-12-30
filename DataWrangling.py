import pandas as pd
import numpy as np

data = {
    "Name": ["Ram", "Sita", "Hari", "Gita", "Ram"],
    "Age": [20, 21, np.nan, 22, 20],
    "Marks": [80, 90, 75, np.nan, 80],
    "City": ["Kathmandu", "Pokhara", "Lalitpur", "Kathmandu", "Kathmandu"]
}

df = pd.DataFrame(data)
print(df)