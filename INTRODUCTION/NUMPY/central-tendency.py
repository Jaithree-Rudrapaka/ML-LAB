import numpy as np

temperatures = np.array([28, 30, 32, 29, 35, 31, 27])

print("Temperatures:", temperatures)

print("Mean:", np.mean(temperatures))
print("Median:", np.median(temperatures))
print("Maximum:", np.max(temperatures))
print("Minimum:", np.min(temperatures))
print("Standard Deviation:", np.std(temperatures))