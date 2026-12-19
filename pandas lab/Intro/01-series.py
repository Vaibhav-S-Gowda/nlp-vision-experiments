import pandas as pd

# Series - A pandas 1-d labeled array that can hold any data type
#         ( Think of it like a single column in a spreadsheet (1-Dimensional))

data = [100, 105, 150, 290, 201]

series = pd.Series(data, index=["a", "b", "c", "d", "e"])

print(series)

print(series[series < 200])