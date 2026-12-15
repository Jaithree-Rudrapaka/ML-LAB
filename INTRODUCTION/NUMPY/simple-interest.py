import numpy as np

principal = 10000
rate = 10
years = np.arange(0, 6)

amount = principal * (1 + rate / 100) ** years

print("Principal Amount: Rs.", principal)
print("Interest Rate:", rate, "%")

print("\nYear-wise Growth:")

for i in range(len(years)):
    interest = amount[i] - principal
    print("Year", years[i], "| Amount: Rs.", round(amount[i], 2), "| Interest: Rs.", round(interest, 2))

print("\nFinal Amount: Rs.", round(amount[-1], 2))
print("Total Interest Earned: Rs.", round(amount[-1] - principal, 2))
