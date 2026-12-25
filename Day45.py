import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def function_1D(x):
    return x ** 2
def gradient_1D(x):
    return 2 * x

def function_2D(x, y):
    return x ** 2 + y ** 2
def gradient_2D(x, y):
    dx = 2 * x
    dy = 2 * y
    return dx, dy

def gradient_descent_1D(x, learning_rate, iterations):
    history = []
    for i in range(iterations):
        grad = gradient_1D(x)
        x -= (learning_rate * grad)
        history.append(x)
    return x, history
def gradient_descent_2D(x, y, learning_rate, iterations):
    history = []
    for i in range(iterations):
        dx, dy = gradient_2D(x, y)
        x -= (learning_rate * dx)
        y -= (learning_rate * dy)
        history.append((x, y))
    return x, y, history

x_start_1D = 10
learning_rate_1D = 0.1
iterations_1D = 50
minimum_1D, history_1D = gradient_descent_1D(x_start_1D, learning_rate_1D, iterations_1D)
print("Minimum value of x: ", minimum_1D)
print("Minimum function value: ", function_1D(minimum_1D))

x_start_2D = 8
y_start_2D = 6
learning_rate_2D = 0.1
iterations_2D = 50
x_min_2D, y_min_2D, history_2D = gradient_descent_2D(x_start_2D, y_start_2D, learning_rate_2D, iterations_2D)
print("Minimum x: ", x_min_2D)
print("Minimum y: ", y_min_2D)
print("Minimum function value: ", function_2D(x_min_2D, y_min_2D))

x_values_1D = np.linspace(-10, 10, 100)
y_values_1D = function_1D(x_values_1D)
plt.plot(x_values_1D, y_values_1D)
plt.scatter(history_1D, [function_1D(x) for x in history_1D], color = "red")
plt.title("Gradient Descent")
plt.xlabel("x")
plt.ylabel("y")
plt.show()

x = np.linspace(-10, 10, 100)
y = np.linspace(-10, 10, 100)
X, Y = np.meshgrid(x, y)
Z = X ** 2 + Y ** 2
fig = plt.figure()
ax = fig.add_subplot(111, projection = '3d')
ax.plot_surface(X, Y, Z, cmap = 'viridis')
history_array = np.array(history_2D)
ax.plot(history_array[:, 0], history_array[:, 1], [function_2D(a, b) for a, b in history_2D], color = "red", marker = 'o')
ax.set_title("2D Gradient Descent")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Loss")
plt.show()