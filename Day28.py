import numpy as np

A = np.array([
    [1, 1, 1],
    [2, 3, 1],
    [1, 2, 3]
])
B = np.array([6, 11, 14])

# Using built-in mathematical methods
sol = np.linalg.solve(A, B)
print(sol)

# Manual Gauss Elimination
n = len(B)
for i in range(n):
    for j in range(i + 1, n):
        factor = A[j][i]/A[i][i]
        A[j] = A[j] - factor * A[i]
        B[j] = B[j] - factor * B[i]
x = np.zeros(n)
for i in range(n - 1, -1, -1):
    x[i] = (B[i] - np.dot(A[i][i + 1:], x[i + 1:])) / A[i][i]
print(x)