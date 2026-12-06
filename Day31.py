import numpy as np

A = np.array([
    [2, 0, 0],
    [0, 3, 1],
    [0, 1, 3]
])
eigenvalues, eigenvectors = np.linalg.eig(A)
# eigenvectors = np.linalg.eigvalsh(A)
print("Eigen Values: ", eigenvalues)
print("Eigen Vectors: \n", eigenvectors)