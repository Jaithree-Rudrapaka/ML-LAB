import pandas as pd

data = {
    "Name": ["Ram", "Ravi", "Sita", "John", "Priya"],
    "Department": ["CSE", "ECE", "CSE", "ECE", "CSE"],
    "Marks": [85, 90, 78, 92, 88]
}

df = pd.DataFrame(data)

# Group data
print("Department-wise Average:")
print(df.groupby("Department")["Marks"].mean())

# Aggregate functions
print("\nSummary:")
print(df["Marks"].agg(["mean", "max", "min"]))

# Count occurrences
print("\nDepartment Count:")
print(df["Department"].value_counts())

# Sort records
print("\nSorted Records:")
print(df.sort_values(by="Marks", ascending=False))

# Pivot Table
print("\nPivot Table:")
print(df.pivot_table(values="Marks",
                     index="Department",
                     aggfunc="mean"))

# Concatenate DataFrames
df1 = pd.DataFrame({"Name": ["Asha", "Kiran"]})
df2 = pd.DataFrame({"Name": ["Meena", "Arun"]})

print("\nConcatenation:")
print(pd.concat([df1, df2], ignore_index=True))

# Merge DataFrames
students = pd.DataFrame({
    "ID": [1, 2],
    "Name": ["Ram", "Ravi"]
})

marks = pd.DataFrame({
    "ID": [1, 2],
    "Marks": [85, 90]
})

print("\nMerge:")
print(pd.merge(students, marks, on="ID"))

# Ranking
df["Rank"] = df["Marks"].rank(ascending=False)
print("\nRanking:")
print(df)