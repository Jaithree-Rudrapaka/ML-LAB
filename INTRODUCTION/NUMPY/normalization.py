import numpy as np

marks = np.array([40, 50, 60, 70, 80, 90])

minimum = np.min(marks)
maximum = np.max(marks)

normalized = (marks - minimum) / (maximum - minimum)

print("Original Data:", marks)
print("Minimum Value:", minimum)
print("Maximum Value:", maximum)
print("Normalized Data:", normalized)
