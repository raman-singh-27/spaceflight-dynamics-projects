import numpy as np
import matplotlib.pyplot as plt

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


# 3. Propagate orbit and calculate ground track
def propagate_orbit(r, v, dt, t_max, mu):

    state = np.array([
        r[0], r[1], r[2],
        v[0], v[1], v[2]
    ])

    latitude_list = []
    longitude_list = []

    for i in range(int(t_max / dt)):

        # Perform one RK4 step
        state = rk4_step(state, dt, mu)

        # Extract position
        r_current = state[0:3]

        x = r_current[0]
        y = r_current[1]
        z = r_current[2]

        # Calculate distance from Earth
        r_mag = np.linalg.norm(r_current)

        # Convert position into latitude and longitude
        latitude = np.degrees(np.arcsin(z / r_mag))

        longitude = np.degrees(np.arctan2(y, x))

        # Store results
        latitude_list.append(latitude)
        longitude_list.append(longitude)

    return latitude_list, longitude_list


# 4. Initial conditions

r = np.array([7000000.0, 0.0, 0.0])

# Circular orbital velocity
v_mag = np.sqrt(mu / np.linalg.norm(r))

dt = 1
t_max = 30000


# 5. Try different inclinations

inclinations = [0, 45, 90]

plt.figure()

for inclination in inclinations:

    # Convert inclination into radians
    i = np.radians(inclination)

    # Calculate initial velocity
    v = np.array([
        0.0,
        v_mag * np.cos(i),
        v_mag * np.sin(i)
    ])

    # Propagate orbit
    latitude_list, longitude_list = propagate_orbit(
        r, v, dt, t_max, mu
    )

    # Plot ground track
    plt.plot(
        longitude_list,
        latitude_list,
        label=f"Inclination = {inclination}°"
    )


# 6. Plot settings

plt.xlabel("Longitude (degrees)")
plt.ylabel("Latitude (degrees)")

plt.title("Ground Track for Different Orbital Inclinations")

plt.xlim(-180, 180)
plt.ylim(-90, 90)

plt.grid(True)

plt.legend()

plt.show()