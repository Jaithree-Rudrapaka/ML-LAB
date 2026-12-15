import pandas as pd

data = {
    "Name": ["Ram", "Ravi", "Sita"],
    "Age": [20, 21, 20],
    "Marks": [85, 90, 78]
}

df = pd.DataFrame(data)

# CSV
df.to_csv("students.csv", index=False)
csv_data = pd.read_csv("students.csv")

print("CSV Data:")
print(csv_data)

# Excel
df.to_excel("students.xlsx", index=False)
excel_data = pd.read_excel("students.xlsx")

print("\nExcel Data:")
print(excel_data)

# JSON
df.to_json("students.json", orient="records", indent=4)
json_data = pd.read_json("students.json")

print("\nJSON Data:")
print(json_data)