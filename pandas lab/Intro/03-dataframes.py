import pandas as pd

# DataFrame = A tabular data structure with rows AND columns. (2 Dimensional)
#             Similar to an Excel spreadsheet

data = {"Name": ["Spongebob", "Patrick", "Squidward"],
        "Age": [30, 35, 50]
        }

df = pd.DataFrame(data, index=["Employee1", "Employee2", "Employee3"])

print(df.iloc[2])

# Add a new column
df["Job"] = ["Associate Software Developer", "Cloud Native Engineer", "Senior Software Engineer"]

# Add a new row
new_row = pd.DataFrame([{"Name": "Sandy", "Age": 28, "Job": "Scientist"}], index=["Employee4"])
df = pd.concat([df, new_row])

# Add multiple row
new_rows = pd.DataFrame([{"Name": "Candy", "Age": 22, "Job": "Data Scientist"},
                        {"Name": "Eugene", "Age": 60, "Job": "Retired"},
                        {"Name": "Square Pants", "Age": 46, "Job": "Manager"}],
                       index=["Employee5", "Employee6", "Employee7"])
df = pd.concat([df, new_rows])

print(df)
