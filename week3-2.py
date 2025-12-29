import numpy as np
a = np.ndarray((2, 2), dtype=int)
b = np.ndarray((2, 2), dtype=int)
a[:] = [[10, 20], [30, 40]]
b[:] = [[1, 2], [3, 4]]
print("Array A:\n", a)
print("Array B:\n", b)
#vector arithmetics
print("Addition:\n", a + b)
print("Subtraction:\n", a - b)
print("Multiplication:\n", a * b)
print("Division:\n", a / b)
