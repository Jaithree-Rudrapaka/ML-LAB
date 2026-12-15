import numpy as np

principal = 10000
rate = 10
years = np.arange(0, 6)

# Calculate simple interest for each year
interest = (principal * rate * years) / 100

# Calculate total amount
amount = principal + interest

print("Simple Interest Simulation")
print("Principal Amount: Rs.", principal)
print("Interest Rate:", rate, "%")

print("\nYear-wise Growth:")

for i in range(len(years)):
    print("Year", years[i], "| Interest: Rs.", round(interest[i], 2), "| Amount: Rs.", round(amount[i], 2))

print("\nFinal Amount: Rs.", round(amount[-1], 2))
print("Total Interest Earned: Rs.", round(interest[-1], 2))