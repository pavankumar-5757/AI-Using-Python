import numpy as np
A = [
    [1, 2, 1],
    [2, 1, 3],
    [1, 1, 2]
]
# B = [13, 8, 13]
rank = np.linalg.matrix_rank(A)
inv = np.linalg.inv(A)
print("Rank: ", rank)
print("Inverse: ")
print(inv)