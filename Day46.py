import numpy as np
import matplotlib.pyplot as plt

def loss(w):
    return (w - 5) ** 2
def gradient(w):
    return 2 * (w - 5)

w = 0.0
learning_rate = 0.1
beta = 0.9
velocity = 0.0

weights = []
losses = []

for step in range(50):
    grad = gradient(w)
    velocity = beta * velocity + grad
    w -= (learning_rate * velocity)
    weights.append(w)
    losses.append(loss(w))
    print(f"Step: {step + 1}, "f"Weight: {w:.4f}, "f"Loss: {loss(w): .6f}")

print("\nFinal weight: ", w)
print("Final Loss: ", loss(w))

plt.plot(losses)
plt.xlabel("Training Steps")
plt.ylabel("Loss")
plt.title("SGD with momentum")
plt.grid()
plt.show()