import numpy as np

# Create arrays
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(a + b)
print(a * b)
print(np.dot(a, b))          # Dot product
print(np.linalg.norm(a))     # Magnitude



import numpy as np

# Function to calculate unit vector

def unit_vector(A):
    magnitude = np.linalg.norm(A)
    unit = A / magnitude
    return unit

# Create a 3D vector

A = np.array([3, 4, 5])

# Calculate unit vector

result = unit_vector(A)

print("Original Vector:", A)
print("Unit Vector:", result)
print("Magnitude of Unit Vector:", np.linalg.norm(result))


import numpy as np
a=np.ones((3,3))
print(a)


import numpy as np
b=np.zeros((3,3))
print(b)


import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 2*np.pi, 100)

y1 = np.sin(x)
y2 = np.cos(x)

plt.plot(x, y1, label="sin(x)")
plt.plot(x, y2, label="cos(x)")

plt.title("Sine and Cosine Functions")
plt.xlabel("x (radians)")
plt.ylabel("y")

plt.legend()
plt.grid(True)

plt.show()