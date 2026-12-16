import numpy as np
import matplotlib.pyplot as plt

# Earth's gravitational parameter
mu = 3.986004418e14

# Initial position and velocity
r = np.array([7000000.0, 0.0])
v = np.array([0.0, 7546.0])

# Time settings
dt = 1
t_max = 30000

# Lists to store results
x_list = []
y_list = []
radius_list = []
time_list = []

# Euler method
for i in range(int(t_max/dt)):

    # Calculate distance
    r_mag = np.linalg.norm(r)

    # Calculate acceleration
    a = -mu * r / r_mag**3

    # Update velocity
    v_new = v + a * dt

    # Update position
    r_new = r + v * dt

    # Update old values
    v = v_new
    r = r_new

    # Store results
    x_list.append(r[0])
    y_list.append(r[1])

    radius_list.append(np.linalg.norm(r))
    time_list.append((i+1)*dt)

# Plot orbit
plt.figure()
plt.plot(x_list, y_list)
plt.xlabel("X Position (m)")
plt.ylabel("Y Position (m)")
plt.title("Orbit using Euler Method (dt = 1)")
plt.axis("equal")
plt.grid(True)
plt.show()

# Plot radius against time
plt.figure()
plt.plot(time_list, radius_list)
plt.xlabel("Time (seconds)")
plt.ylabel("Distance from Earth (m)")
plt.title("Orbital Radius vs Time (dt = 1)")
plt.grid(True)
plt.show()

print("Final radius:", radius_list[-1], "m")


import numpy as np
import matplotlib.pyplot as plt

# Earth's gravitational parameter
mu = 3.986004418e14

# Initial position and velocity
r = np.array([7000000.0, 0.0])
v = np.array([0.0, 7546.0])

# Time settings
dt = 0.1
t_max = 30000

# Lists to store results
x_list = []
y_list = []
radius_list = []
time_list = []

# Euler method
for i in range(int(t_max/dt)):

    # Calculate distance
    r_mag = np.linalg.norm(r)

    # Calculate acceleration
    a = -mu * r / r_mag**3

    # Update velocity
    v_new = v + a * dt

    # Update position
    r_new = r + v * dt

    # Update old values
    v = v_new
    r = r_new

    # Store results
    x_list.append(r[0])
    y_list.append(r[1])

    radius_list.append(np.linalg.norm(r))
    time_list.append((i+1)*dt)

# Plot orbit
plt.figure()
plt.plot(x_list, y_list)
plt.xlabel("X Position (m)")
plt.ylabel("Y Position (m)")
plt.title("Orbit using Euler Method (dt = 0.1)")
plt.axis("equal")
plt.grid(True)
plt.show()

# Plot radius against time
plt.figure()
plt.plot(time_list, radius_list)
plt.xlabel("Time (seconds)")
plt.ylabel("Distance from Earth (m)")
plt.title("Orbital Radius vs Time (dt = 0.1)")
plt.grid(True)
plt.show()

print("Final radius:", radius_list[-1], "m")