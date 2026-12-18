import numpy as np
import matplotlib.pyplot as plt

# Earth's gravitational parameter
mu = 3.986004418e14


# 1. Calculate derivatives
def derivatives(state, mu):

    x = state[0]
    y = state[1]

    vx = state[2]
    vy = state[3]

    # Calculate distance from Earth
    r_mag = np.sqrt(x**2 + y**2)

    # Calculate acceleration
    ax = -mu * x / r_mag**3
    ay = -mu * y / r_mag**3

    return np.array([vx, vy, ax, ay])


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

    state = np.array([r[0], r[1], v[0], v[1]])

    x_list = []
    y_list = []
    radius_list = []
    time_list = []

    for i in range(int(t_max / dt)):

        # Perform one RK4 step
        state = rk4_step(state, dt, mu)

        # Extract position
        r_current = state[0:2]

        # Store results
        x_list.append(r_current[0])
        y_list.append(r_current[1])

        radius_list.append(np.linalg.norm(r_current))

        time_list.append((i + 1) * dt)

    # Extract final position and velocity
    final_r = state[0:2]
    final_v = state[2:4]

    return x_list, y_list, radius_list, time_list, final_r, final_v


# 4. Calculate all six orbital elements
def calculate_orbital_elements(r, v, mu):

    # Convert 2D vectors into 3D vectors
    r = np.array([r[0], r[1], 0.0])
    v = np.array([v[0], v[1], 0.0])

    # Magnitudes
    r_mag = np.linalg.norm(r)
    v_mag = np.linalg.norm(v)

    # Specific angular momentum
    h = np.cross(r, v)
    h_mag = np.linalg.norm(h)

    # Specific orbital energy
    energy = (v_mag**2 / 2) - (mu / r_mag)

    # Semi-major axis
    a = -mu / (2 * energy)

    # Eccentricity vector
    e_vector = (np.cross(v, h) / mu) - (r / r_mag)

    # Eccentricity magnitude
    e = np.linalg.norm(e_vector)

    # Inclination
    inclination = np.degrees(
        np.arccos(np.clip(h[2] / h_mag, -1.0, 1.0))
    )

    # Node vector
    k = np.array([0.0, 0.0, 1.0])
    n = np.cross(k, h)
    n_mag = np.linalg.norm(n)

    # RAAN
    if n_mag < 1e-10:
        raan = None
    else:
        raan = np.degrees(
            np.arctan2(n[1], n[0])
        ) % 360

    # Argument of Periapsis
    if n_mag < 1e-10 or e < 1e-10:
        omega = None
    else:
        cos_omega = np.dot(n, e_vector) / (n_mag * e)

        sin_omega = np.dot(
            h, np.cross(n, e_vector)
        ) / (h_mag * n_mag * e)

        omega = np.degrees(
            np.arctan2(sin_omega, cos_omega)
        ) % 360

    # True Anomaly
    if e < 1e-10:
        nu = None
    else:
        cos_nu = np.dot(e_vector, r) / (e * r_mag)

        sin_nu = np.dot(
            h, np.cross(e_vector, r)
        ) / (h_mag * e * r_mag)

        nu = np.degrees(
            np.arctan2(sin_nu, cos_nu)
        ) % 360

    return (
        r_mag, v_mag, h_mag, energy, a,
        e, inclination, raan, omega, nu
    )


# 5. Initial conditions
r = np.array([7000000.0, 0.0])

v = np.array([0.0, 7546.0])

dt = 1
t_max = 30000


# 6. Calculate initial orbital elements
initial_elements = calculate_orbital_elements(r, v, mu)


# 7. Run simulation
x_list, y_list, radius_list, time_list, final_r, final_v = propagate_orbit(
    r, v, dt, t_max, mu
)


# 8. Calculate final orbital elements
final_elements = calculate_orbital_elements(final_r, final_v, mu)


# 9. Compare initial and final orbital elements

names = [
    "Position magnitude (m)",
    "Velocity magnitude (m/s)",
    "Angular momentum magnitude (m^2/s)",
    "Specific energy (J/kg)",
    "Semi-major axis (m)",
    "Eccentricity",
    "Inclination (degrees)",
    "RAAN (degrees)",
    "Argument of Periapsis (degrees)",
    "True Anomaly (degrees)"
]

print("\nINITIAL vs FINAL ORBITAL ELEMENTS")
print("----------------------------------------------")

for i in range(len(names)):

    print("\n", names[i])

    print("Initial:", initial_elements[i])

    print("Final:  ", final_elements[i])

    if initial_elements[i] is not None and final_elements[i] is not None:
        print("Difference:", final_elements[i] - initial_elements[i])
    else:
        print("Difference: Undefined")


# 10. Plot orbit
plt.figure()

plt.plot(x_list, y_list)

plt.xlabel("X Position (m)")
plt.ylabel("Y Position (m)")

plt.title("Orbit using RK4 Method")

plt.axis("equal")
plt.grid(True)

plt.show()


# 11. Plot radius vs time
plt.figure()

plt.plot(time_list, radius_list)

plt.xlabel("Time (seconds)")
plt.ylabel("Distance from Earth (m)")

plt.title("Orbital Radius vs Time")

plt.grid(True)

plt.show()


# 12. Print final position and velocity
print("\nFINAL STATE")
print("----------------------------------------------")

print("Final position:", final_r, "m")
print("Final velocity:", final_v, "m/s")