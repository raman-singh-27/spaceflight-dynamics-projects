import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

mu = 3.986004418e14

# Time settings
dt = 5
t_max = 12000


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

    return x_list, y_list, z_list


# ==================================
# ORBIT 1: Circular orbit
# ==================================

r1 = np.array([7000000.0, 0.0, 0.0])

v1_speed = np.sqrt(mu / np.linalg.norm(r1))

v1 = np.array([0.0, v1_speed, 0.0])

x1, y1, z1 = propagate_orbit(r1, v1, dt, t_max, mu)


# ==================================
# ORBIT 2: Elliptical orbit
# ==================================

a = 10000000.0
e = 0.4

rp = a * (1 - e)

r2 = np.array([rp, 0.0, 0.0])

vp = np.sqrt(mu * (1 + e) / (a * (1 - e)))

v2 = np.array([0.0, vp, 0.0])

x2, y2, z2 = propagate_orbit(r2, v2, dt, t_max, mu)


# ==================================
# ORBIT 3: Inclined orbit (45 degrees)
# ==================================

r3 = np.array([7000000.0, 0.0, 0.0])

v3_speed = np.sqrt(mu / np.linalg.norm(r3))

i = np.radians(45)

v3 = np.array([
    0.0,
    v3_speed * np.cos(i),
    v3_speed * np.sin(i)
])

x3, y3, z3 = propagate_orbit(r3, v3, dt, t_max, mu)


# ==================================
# ORBIT 4: LEO orbit (300 km altitude)
# ==================================

r4 = np.array([6671000.0, 0.0, 0.0])

v4_speed = np.sqrt(mu / np.linalg.norm(r4))

v4 = np.array([0.0, v4_speed, 0.0])

x4, y4, z4 = propagate_orbit(r4, v4, dt, t_max, mu)


# ==================================
# ORBIT 5: Higher orbit (2000 km altitude)
# ==================================

r5 = np.array([8371000.0, 0.0, 0.0])

v5_speed = np.sqrt(mu / np.linalg.norm(r5))

v5 = np.array([0.0, v5_speed, 0.0])

x5, y5, z5 = propagate_orbit(r5, v5, dt, t_max, mu)


# ==================================
# PLOT ALL ORBITS TOGETHER
# ==================================

fig = plt.figure()

ax = fig.add_subplot(111, projection='3d')

ax.plot(x1, y1, z1, label="Circular Orbit")
ax.plot(x2, y2, z2, label="Elliptical Orbit")
ax.plot(x3, y3, z3, label="45 Degree Inclined Orbit")
ax.plot(x4, y4, z4, label="LEO - 300 km")
ax.plot(x5, y5, z5, label="Higher Orbit - 2000 km")

# Earth at origin
ax.scatter(0, 0, 0, color='blue', label="Earth Centre")

ax.set_xlabel("X (m)")
ax.set_ylabel("Y (m)")
ax.set_zlabel("Z (m)")

ax.set_title("Comparison of Different Satellite Orbits")

ax.legend()

plt.show()