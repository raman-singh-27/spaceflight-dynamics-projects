
import numpy as np

# Earth's gravitational parameter
mu = 3.986004418e14

# Initial position and velocity (3D)
r = np.array([7000000.0, 0.0, 0.0])
v = np.array([0.0, 7546.0, 0.0])


# 1. Magnitude of position and velocity
def calculate_magnitudes(r, v):

    r_mag = np.linalg.norm(r)
    v_mag = np.linalg.norm(v)

    return r_mag, v_mag


# 2. Specific angular momentum
def calculate_angular_momentum(r, v):

    h = np.cross(r, v)
    h_mag = np.linalg.norm(h)

    return h, h_mag


# 3. Specific orbital energy
def calculate_energy(r_mag, v_mag, mu):

    energy = (v_mag**2 / 2) - (mu / r_mag)

    return energy


# 4. Semi-major axis
def calculate_semi_major_axis(energy, mu):

    a = -mu / (2 * energy)

    return a


# 5. Eccentricity vector and eccentricity
def calculate_eccentricity(r, v, h, mu):

    r_mag = np.linalg.norm(r)

    e_vector = (np.cross(v, h) / mu) - (r / r_mag)

    e_mag = np.linalg.norm(e_vector)

    return e_vector, e_mag


# 6. Inclination
def calculate_inclination(h):

    h_mag = np.linalg.norm(h)

    i = np.arccos(h[2] / h_mag)

    i_deg = np.degrees(i)

    return i_deg


# --------------------------------
# Calculate all orbital elements
# --------------------------------

r_mag, v_mag = calculate_magnitudes(r, v)

h, h_mag = calculate_angular_momentum(r, v)

energy = calculate_energy(r_mag, v_mag, mu)

a = calculate_semi_major_axis(energy, mu)

e_vector, e_mag = calculate_eccentricity(r, v, h, mu)

inclination = calculate_inclination(h)


# --------------------------------
# Print results
# --------------------------------

print("ORBITAL ELEMENTS")
print("-------------------------")

print("Position magnitude:", r_mag, "m")
print("Velocity magnitude:", v_mag, "m/s")

print("Angular momentum vector:", h)
print("Angular momentum magnitude:", h_mag, "m^2/s")

print("Specific orbital energy:", energy, "J/kg")

print("Semi-major axis:", a, "m")

print("Eccentricity vector:", e_vector)
print("Eccentricity:", e_mag)

print("Inclination:", inclination, "degrees")
