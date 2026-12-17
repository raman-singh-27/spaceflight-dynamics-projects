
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
        r = state[0:2]

        # Store results
        x_list.append(r[0])
        y_list.append(r[1])

        radius_list.append(np.linalg.norm(r))

        time_list.append((i + 1) * dt)

    return x_list, y_list, radius_list, time_list


# 4. Initial conditions
r = np.array([7000000.0, 0.0])

v = np.array([0.0, 7546.0])

dt = 1
t_max = 30000


# 5. Run simulation
x_list, y_list, radius_list, time_list = propagate_orbit(
    r, v, dt, t_max, mu
)


# 6. Plot orbit
plt.figure()

plt.plot(x_list, y_list)

plt.xlabel("X Position (m)")
plt.ylabel("Y Position (m)")

plt.title("Orbit using RK4 Method")

plt.axis("equal")
plt.grid(True)

plt.show()


# 7. Plot radius vs time
plt.figure()

plt.plot(time_list, radius_list)

plt.xlabel("Time (seconds)")
plt.ylabel("Distance from Earth (m)")

plt.title("Orbital Radius vs Time")

plt.grid(True)

plt.show()


# 8. Final radius
print("Final radius:", radius_list[-1], "m")
