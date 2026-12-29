import numpy as np


# Inputs
x1, x2 = 1, 2

target = 1

# Hidden layer weights
w1, w2 = 0.1, 0.2
w3, w4 = 0.3, 0.4

# Output layer weights
v1, v2 = 0.5, 0.6

# Hidden layer bias
b1, b2 = 0.1, 0.1

# Output layer bias
b3 = 0.1

learning_rate = 0.1

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

z1 = x1 * w1 + x2 * w2 + b1
h1 = sigmoid(z1)

z2 = x1 * w3 + x2 * w4 + b2
h2 = sigmoid(z2)

z3 = h1 * v1 + h2 * v2 + b3
prediction = sigmoid(z3)

loss = 0.5 * (prediction - target) ** 2

dL_dz3 = ((prediction - target) * prediction * (1 - prediction))

dL_dv1 = dL_dz3 * h1
dL_dv2 = dL_dz3 * h2
dL_ddb3 = dL_dz3

dL_dw1 = dL_dz3 * v1 * h1 * (1 - h1) * x1
dL_dw2 = dL_dz3 * v1 * h1 * (1 - h1) * x2
dL_dw3 = dL_dz3 * v2 * h2 * (1 - h2) * x1
dL_dw4 = dL_dz3 * v2 * h2 * (1 - h2) * x2

print("Prediction: ", prediction)
print("Loss: ", loss)
print("Gradient w1: ", dL_dw1)
print("Gradient w2: ", dL_dw2)
print("Gradient w3: ", dL_dw3)
print("Gradient w4: ", dL_dw4)

w1 -= learning_rate * dL_dw1
w2 -= learning_rate * dL_dw2
w3 -= learning_rate * dL_dw3
w4 -= learning_rate * dL_dw4

v1 -= learning_rate * dL_dv1
v2 -= learning_rate * dL_dv2

print("Updated weights: ", w1, w2, w3, w4, v1, v2)