import numpy as np
import matplotlib.pyplot as plt

# 1. Earth's gravitational parameter
mu = 3.986004418e14

# 2. Initial position and velocity
r = np.array([7000000, 0.0])

v = np.array([0.0, 7546.0])

# 3. Time settings
dt = 1
t_max = 6000

# 4. Lists to store position
x_list = []
y_list = []

# 5. Euler method
for i in range(int(t_max/dt)):

    # Calculate current distance
    r_mag = np.linalg.norm(r)

    # Calculate gravitational acceleration
    a = -mu * r / r_mag**3

    # Update velocity
    v_new = v + a * dt

    # Update position
    r_new = r + v * dt

    # Update old values
    v = v_new
    r = r_new

    # Store position
    x_list.append(r[0])
    y_list.append(r[1])

# 6. Plot orbit
plt.plot(x_list, y_list)

plt.xlabel("X Position (m)")
plt.ylabel("Y Position (m)")
plt.title("Satellite Orbit using Euler Method")

plt.axis("equal")
plt.grid(True)

plt.show()