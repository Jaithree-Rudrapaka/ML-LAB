import numpy as np

A = np.array([[2, 3],
              [4, 1]])

B = np.array([[5, 2],
              [3, 6]])

print("Matrix A:")
print(A)

print("\nMatrix B:")
print(B)

print("\n1. Matrix Multiplication:")
print(np.matmul(A, B))

print("\n2. Dot Product:")
print(np.dot(A, B))

C = np.array([[2, 1],
              [1, 3]])

D = np.array([5, 6])

print("\n3. Solving Linear Equations:")
print(np.linalg.solve(C, D))

print("\n4. Matrix Inverse:")
print(np.linalg.inv(A))

print("\n5. Determinant:")
print(np.linalg.det(A))

print("\n6. Matrix Transpose:")
print(np.transpose(A))