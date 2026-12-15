import numpy as np

# 1. Generate random integers
print("Random Integers:")
print(np.random.randint(1, 100, 5))

# 2. Generate random decimal numbers
print("\nRandom Decimals using rand():")
print(np.random.rand(5))

# 3. Generate a 2D array of random numbers
print("\nRandom 2D Array:")
print(np.random.random((2, 3)))

# 4. Generate normally distributed random numbers
print("\nNormal Distribution:")
print(np.random.randn(5))

# 5. Randomly select elements
names = np.array(["Ram", "Ravi", "Sita", "John", "Priya"])
print("\nRandom Selection:")
print(np.random.choice(names, 3, replace=False))

# 6. Generate repeatable random numbers
print("\nRepeatable Random Numbers:")
np.random.seed(42)
print(np.random.randint(1, 100, 5))