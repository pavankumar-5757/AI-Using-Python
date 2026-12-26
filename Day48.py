import numpy as np
import math

def taylor_exp(x, n):
    res = 0
    for i in range(n):
        res += (x ** i) / factorial(n)
    return res

def factorial(n):
    res = 1
    for i in range(1, n + 1):
        res *= i
    return res

x = 0.5
print("Taylor Approximation: ", taylor_exp(x, 5))
print("Actual Value: ", math.exp(0.2))