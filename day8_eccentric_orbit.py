
import numpy as np
import matplotlib.pyplot as plt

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


# 3. Propagate orbit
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

        state = rk4_step(state, dt, mu)

        r_current = state[0:3]

        x_list.append(r_current[0])
        y_list.append(r_current[1])
        z_list.append(r_current[2])

        radius_list.append(np.linalg.norm(r_current))

        time_list.append((i + 1) * dt)

    final_r = state[0:3]
    final_v = state[3:6]

    return (
        x_list, y_list, z_list,
        radius_list, time_list,
        final_r, final_v
    )


# 4. Calculate orbital elements
def calculate_orbital_elements(r, v, mu):

    r_mag = np.linalg.norm(r)
    v_mag = np.linalg.norm(v)

    h = np.cross(r, v)
    h_mag = np.linalg.norm(h)

    energy = (v_mag**2 / 2) - (mu / r_mag)

    a = -mu / (2 * energy)

    e_vector = (np.cross(v, h) / mu) - (r / r_mag)

    e = np.linalg.norm(e_vector)

    rp = a * (1 - e)
    ra = a * (1 + e)

    return r_mag, v_mag, h_mag, energy, a, e, rp, ra


# 5. Initial conditions

a = 10000000.0
e = 0.4

# Calculate Periapsis distance
rp = a * (1 - e)

# Calculate velocity at Periapsis
vp = np.sqrt(mu * (1 + e) / (a * (1 - e)))

# Initial position
r = np.array([rp, 0.0, 0.0])

# Initial velocity
v = np.array([0.0, vp, 0.0])

dt = 1
t_max = 12000


# 6. Calculate initial orbital elements
initial_elements = calculate_orbital_elements(r, v, mu)


# 7. Propagate orbit
(
    x_list, y_list, z_list,
    radius_list, time_list,
    final_r, final_v
) = propagate_orbit(r, v, dt, t_max, mu)


# 8. Calculate final orbital elements
final_elements = calculate_orbital_elements(final_r, final_v, mu)


# 9. Print orbital elements

names = [
    "Position magnitude (m)",
    "Velocity magnitude (m/s)",
    "Angular momentum magnitude (m^2/s)",
    "Specific energy (J/kg)",
    "Semi-major axis (m)",
    "Eccentricity",
    "Periapsis distance (m)",
    "Apoapsis distance (m)"
]

print("\nINITIAL ORBITAL ELEMENTS")
print("--------------------------------")

for i in range(len(names)):
    print(names[i], ":", initial_elements[i])

print("\nFINAL ORBITAL ELEMENTS")
print("--------------------------------")

for i in range(len(names)):
    print(names[i], ":", final_elements[i])


# 10. Plot 3D orbit

fig = plt.figure()

ax = fig.add_subplot(111, projection='3d')

ax.plot(x_list, y_list, z_list, label="Satellite Orbit")

# Mark Earth
ax.scatter(0, 0, 0, label="Earth")

# Mark Periapsis
ax.scatter(rp, 0, 0, label="Periapsis")

# Mark Apoapsis
ra = a * (1 + e)

ax.scatter(-ra, 0, 0, label="Apoapsis")

ax.set_xlabel("X Position (m)")
ax.set_ylabel("Y Position (m)")
ax.set_zlabel("Z Position (m)")

ax.set_title("Elliptical Orbit using RK4")

ax.legend()

plt.show()


# 11. Plot radius vs time

plt.figure()

plt.plot(time_list, radius_list)

plt.xlabel("Time (seconds)")
plt.ylabel("Distance from Earth (m)")

plt.title("Orbital Radius vs Time")

plt.grid(True)

plt.show()