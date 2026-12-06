import numpy as np

v1 = np.array([1, 1], dtype = float)
v2 = np.array([1, 0], dtype = float)

# Orthogonality
u1 = v1

projection = (np.dot(v2, u1) / np.dot(u1, u1)) * u1

u2 = v2 - projection

print("First orthogonal vector: ", u1)
print("Second orthogonal vector: ", u2)

print("Dot product: ", np.dot(u1, u2))

# Orthonormal vectors
e1 = u1 / np.linalg.norm(u1)
e2 = u2 / np.linalg.norm(u2)
print(e1)
print(e2)
print("Dot product: ", np.dot(e1, e2))
print("Length of e1: ", np.linalg.norm(e1))
print("Length of e2: ", np.linalg.norm(e2))