import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Earth's gravitational parameter
mu = 3.986004418e14

# Desired orbital inclination
i = np.radians(45)

# Initial position
r = np.array([7000000.0, 0.0, 0.0])

# Circular orbital velocity
v_circular = np.sqrt(mu / np.linalg.norm(r))

# Initial velocity components
v = np.array([
    0.0,
    v_circular * np.cos(i),
    v_circular * np.sin(i)
])

# Time settings
dt = 1
t_max = 6000


# 1. Calculate derivatives
def derivatives(state, mu):

    x = state[0]
    y = state[1]
    z = state[2]

    vx = state[3]
    vy = state[4]
    vz = state[5]

    r_mag = np.sqrt(x**2 + y**2 + z**2)

    ax = -mu * x / r_mag**3
    ay = -mu * y / r_mag**3
    az = -mu * z / r_mag**3

    return np.array([vx, vy, vz, ax, ay, az])


# 2. RK4 step
def rk4_step(state, dt, mu):

    k1 = derivatives(state, mu)
    k2 = derivatives(state + 0.5 * dt * k1, mu)
    k3 = derivatives(state + 0.5 * dt * k2, mu)
    k4 = derivatives(state + dt * k3, mu)

    new_state = state + (dt / 6) * (
        k1 + 2*k2 + 2*k3 + k4
    )

    return new_state


# 3. Propagate orbit
def propagate_orbit(r, v, dt, t_max, mu):

    state = np.array([
        r[0], r[1], r[2],
        v[0], v[1], v[2]
    ])

    x_list = []
    y_list = []
    z_list = []

    for i in range(int(t_max / dt)):

        state = rk4_step(state, dt, mu)

        x_list.append(state[0])
        y_list.append(state[1])
        z_list.append(state[2])

    final_r = state[0:3]
    final_v = state[3:6]

    return x_list, y_list, z_list, final_r, final_v


# 4. Function to calculate inclination
def calculate_inclination(r, v):

    h = np.cross(r, v)

    h_mag = np.linalg.norm(h)

    inclination = np.degrees(
        np.arccos(np.clip(h[2] / h_mag, -1, 1))
    )

    return inclination


# 5. Calculate initial inclination
initial_inclination = calculate_inclination(r, v)


# 6. Propagate
x_list, y_list, z_list, final_r, final_v = propagate_orbit(
    r, v, dt, t_max, mu
)


# 7. Calculate final inclination
final_inclination = calculate_inclination(final_r, final_v)


# 8. Print results
print("Initial velocity:", v)

print("\nInitial inclination:",
      initial_inclination, "degrees")

print("Final inclination:",
      final_inclination, "degrees")


# 9. Plot orbit in 3D
fig = plt.figure()

ax = fig.add_subplot(111, projection='3d')

ax.plot(x_list, y_list, z_list)

ax.scatter(0, 0, 0, color='blue', label='Earth centre')

ax.set_xlabel("X (m)")
ax.set_ylabel("Y (m)")
ax.set_zlabel("Z (m)")

ax.set_title("45 Degree Inclined Orbit")

ax.legend()

plt.show()