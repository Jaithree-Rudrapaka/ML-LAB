import pandas as pd

data = {
    "Name": ["Ram", "Ravi", "Sita", "John", "Priya"],
    "Age": [20, 21, 20, 22, 21],
    "Marks": [85, 90, 78, 92, 88]
}

df = pd.DataFrame(data)

print("DataFrame:")
print(df)

print("\nFirst 2 Rows:")
print(df.head(2))

print("\nLast 2 Rows:")
print(df.tail(2))

print("\nShape:", df.shape)

print("\nColumns:", df.columns)

print("\nData Types:")
print(df.dtypes)

print("\nInformation:")
df.info()

print("\nStatistical Summary:")
print(df.describe())