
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

# RK4 method
for i in range(int(t_max/dt)):

    # Define state vector
    state = np.array([r[0], r[1], v[0], v[1]])

    # Calculate derivatives
    def derivatives(state):

        x = state[0]
        y = state[1]
        vx = state[2]
        vy = state[3]

        # Calculate distance
        r_mag = np.sqrt(x**2 + y**2)

        # Calculate acceleration
        ax = -mu * x / r_mag**3
        ay = -mu * y / r_mag**3

        return np.array([vx, vy, ax, ay])

    # RK4 calculations
    k1 = derivatives(state)
    k2 = derivatives(state + 0.5 * dt * k1)
    k3 = derivatives(state + 0.5 * dt * k2)
    k4 = derivatives(state + dt * k3)

    # Update state
    new_state = state + (dt/6) * (k1 + 2*k2 + 2*k3 + k4)

    # Update position and velocity
    r = new_state[0:2]
    v = new_state[2:4]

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
plt.title("Orbit using RK4 Method (dt = 1)")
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
