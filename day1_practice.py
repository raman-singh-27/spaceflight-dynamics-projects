import numpy as np

# Create arrays
a = np.array([1, 2, 3, 4, 5])
b = np.linspace(0, 10, 11)

print(a)
print(b)
print(a * 2)
print(np.linalg.norm(a))   # magnitude of vector


import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 100)
y = np.sin(x)

plt.plot(x, y)
plt.title("Sine Wave")
plt.xlabel("x")
plt.ylabel("sin(x)")
plt.grid(True)
plt.show()

import numpy as np
import matplotlib.pyplot as plt
a=np.array([[1,2,3],[4,5,6],[7,8,9]]

)
b=np.array([[10,11,12],[13,14,15],[16,17,18]])
print(np.linalg.norm(a))  # determinant of matrix a
print(np.linalg.norm(b))  # determinant of matrix b
r = 5

# Generate angles
theta = np.linspace(0, 2*np.pi, 100)

# Parametric equations
x = r * np.cos(theta)
y = r * np.sin(theta)

# Plotting
plt.plot(x, y)

plt.xlabel("X")
plt.ylabel("Y")
plt.title("Circle")

plt.axis("equal")
plt.grid(True)
plt.show()

import numpy as np
import matplotlib.pyplot as plt

# Initial conditions
u = 20
angle = 45
g = 9.81

# Convert degrees into radians
theta = np.radians(angle)

# Calculate total flight time
T = 2 * u * np.sin(theta) / g

# Generate time values
t = np.linspace(0, T, 100)

# Calculate positions
x = u * np.cos(theta) * t
y = u * np.sin(theta) * t - 0.5 * g * t**2

# Plot trajectory
plt.plot(x, y)

plt.xlabel("Horizontal Distance (m)")
plt.ylabel("Vertical Height (m)")
plt.title("Projectile Motion")

plt.grid(True)
plt.show()