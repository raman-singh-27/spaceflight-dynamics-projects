
import numpy as np
import matplotlib.pyplot as plt

# 1. Gravitational Parameter

def gravitational_parameter(M):
    G = 6.67430e-11
    mu = G * M
    return mu

M_earth = 5.972e24

mu_earth = gravitational_parameter(M_earth)

print("Gravitational Parameter of Earth:", mu_earth, "m^3/s^2")


# 2. Magnitude of 3D Vector

def vector_magnitude(vector):
    return np.linalg.norm(vector)

r_vector = np.array([3, 4, 5])

mag = vector_magnitude(r_vector)

print("\nVector:", r_vector)
print("Magnitude:", mag)


# 3. Circular Orbit Plot

r = 7000

theta = np.linspace(0, 2*np.pi, 300)

x = r * np.cos(theta)
y = r * np.sin(theta)

plt.plot(x, y)

plt.xlabel("X Position (km)")
plt.ylabel("Y Position (km)")
plt.title("Circular Orbital Path (r = 7000 km)")

plt.grid(True)
plt.axis("equal")

plt.show()