
import numpy as np
import matplotlib.pyplot as plt

# Import 3D plotting tools
from mpl_toolkits.mplot3d import Axes3D

# Earth's gravitational parameter
mu = 3.986004418e14


# 1. Calculate derivatives
def derivatives(state, mu):

    x = state[0]
    y = state[1]
    z = state[2]

    vx = state[3]
    vy = state[4]
    vz = state[5]

    # Calculate distance from Earth
    r_mag = np.sqrt(x**2 + y**2 + z**2)

    # Calculate acceleration
    ax = -mu * x / r_mag**3
    ay = -mu * y / r_mag**3
    az = -mu * z / r_mag**3

    return np.array([vx, vy, vz, ax, ay, az])


# 2. Perform one RK4 step
def rk4_step(state, dt, mu):

    k1 = derivatives(state, mu)

    k2 = derivatives(state + 0.5 * dt * k1, mu)

    k3 = derivatives(state + 0.5 * dt * k2, mu)

    k4 = derivatives(state + dt * k3, mu)

    new_state = state + (dt / 6) * (
        k1 + 2*k2 + 2*k3 + k4
    )

    return new_state


# 3. Propagate the orbit
def propagate_orbit(r, v, dt, t_max, mu):

    state = np.array([
        r[0], r[1], r[2],
        v[0], v[1], v[2]
    ])

    x_list = []
    y_list = []
    z_list = []

    radius_list = []
    time_list = []

    for i in range(int(t_max / dt)):

        # Perform one RK4 step
        state = rk4_step(state, dt, mu)

        # Extract position
        r_current = state[0:3]

        # Store results
        x_list.append(r_current[0])
        y_list.append(r_current[1])
        z_list.append(r_current[2])

        radius_list.append(np.linalg.norm(r_current))

        time_list.append((i + 1) * dt)

    # Extract final position and velocity
    final_r = state[0:3]
    final_v = state[3:6]

    return (
        x_list, y_list, z_list,
        radius_list, time_list,
        final_r, final_v
    )


# 4. Initial conditions

# Initial position
r = np.array([7000000.0, 0.0, 0.0])

# Initial velocity
v = np.array([0.0, 7546.0, 0.0])

dt = 1
t_max = 30000


# 5. Run simulation
(
    x_list, y_list, z_list,
    radius_list, time_list,
    final_r, final_v
) = propagate_orbit(r, v, dt, t_max, mu)


# 6. Print final position and velocity
print("\nFINAL STATE")
print("--------------------------------")

print("Final position:", final_r, "m")
print("Final velocity:", final_v, "m/s")


# 7. Plot 3D orbit
fig = plt.figure()

ax = fig.add_subplot(111, projection='3d')

ax.plot(x_list, y_list, z_list)

ax.set_xlabel("X Position (m)")
ax.set_ylabel("Y Position (m)")
ax.set_zlabel("Z Position (m)")

ax.set_title("3D Orbit Propagation using RK4")

plt.show()


# 8. Plot orbital radius vs time
plt.figure()

plt.plot(time_list, radius_list)

plt.xlabel("Time (seconds)")
plt.ylabel("Distance from Earth (m)")

plt.title("Orbital Radius vs Time")

plt.grid(True)

plt.show()
