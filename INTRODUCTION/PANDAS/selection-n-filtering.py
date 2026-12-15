import pandas as pd

data = {
    "Name": ["Ram", "Ravi", "Sita", "John", "Ram"],
    "Age": [20, 21, None, 22, 20],
    "Marks": [85, 90, 78, None, 85]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

print("\nUsing loc:")
print(df.loc[0:2, ["Name", "Marks"]])

print("\nUsing iloc:")
print(df.iloc[0:3, 0:2])

print("\nMarks Above 80:")
print(df[df["Marks"] > 80])

print("\nMissing Values:")
print(df.isnull())

print("\nAfter Filling Missing Values:")
print(df.fillna(0))

print("\nAfter Removing Missing Values:")
print(df.dropna())

print("\nAfter Removing Duplicates:")
print(df.drop_duplicates())