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


# 7. RAAN
def calculate_raan(h):

    k = np.array([0.0, 0.0, 1.0])

    n = np.cross(k, h)
    n_mag = np.linalg.norm(n)

    if n_mag < 1e-10:
        return None

    raan = np.arctan2(n[1], n[0])

    raan_deg = np.degrees(raan) % 360

    return raan_deg


# 8. True Anomaly
def calculate_true_anomaly(r, h, e_vector, e_mag):

    r_mag = np.linalg.norm(r)
    h_mag = np.linalg.norm(h)

    if e_mag < 1e-10:
        return None

    cos_nu = np.dot(e_vector, r) / (e_mag * r_mag)

    sin_nu = np.dot(h, np.cross(e_vector, r)) / (h_mag * e_mag * r_mag)

    nu = np.arctan2(sin_nu, cos_nu)

    nu_deg = np.degrees(nu) % 360

    return nu_deg


# -----------------------------------
# Calculate all orbital elements
# -----------------------------------

r_mag, v_mag = calculate_magnitudes(r, v)

h, h_mag = calculate_angular_momentum(r, v)

energy = calculate_energy(r_mag, v_mag, mu)

a = calculate_semi_major_axis(energy, mu)

e_vector, e_mag = calculate_eccentricity(r, v, h, mu)

inclination = calculate_inclination(h)

raan = calculate_raan(h)

true_anomaly = calculate_true_anomaly(r, h, e_vector, e_mag)


# -----------------------------------
# Print results
# -----------------------------------

print("ORBITAL ELEMENTS")
print("-------------------------")

print("Position magnitude:", r_mag, "m")
print("Velocity magnitude:", v_mag, "m/s")

print("Angular momentum vector:", h)
print("Angular momentum magnitude:", h_mag)

print("Specific orbital energy:", energy, "J/kg")

print("Semi-major axis:", a, "m")

print("Eccentricity vector:", e_vector)
print("Eccentricity:", e_mag)

print("Inclination:", inclination, "degrees")

print("RAAN:", raan if raan is not None else "Undefined")

print("True anomaly:",
      true_anomaly if true_anomaly is not None else "Undefined")