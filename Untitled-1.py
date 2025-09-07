import pandas as pd
print(pd.__version__)
# 2.0.3

import pandas as pd
import pandas as pd

data = [10, 20, 30, 40]
s = pd.Series(data)
print(s)
# 0    10


import pandas as pd

data = {
    "Name": ["Raj", "Anu", "Kumar"],
    "Age": [22, 25, 24],
    "Mark": [85, 90, 88]
}

df = pd.DataFrame(data)
print(df)
#     Name  Age  Mark
# 0    Raj   22    85
# 1    Anu   25    90
# 2  Kumar   24    88
import pandas as pd

df = pd.read_csv("students.csv")
print(df)


import pandas as pd  

# Sample CSV read (assume students.csv already irukku)
df = pd.read_csv("students.csv")

# 🔹 First 5 rows
print(df.head())

# 🔹 Last 5 rows
print(df.tail())

# 🔹 Shape (rows, columns)
print(df.shape)

# 🔹 Column names
print(df.columns)

# 🔹 Info about dataset
print(df.info())

# 🔹 Statistical summary (only for numbers)
print(df.describe())
