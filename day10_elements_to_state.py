import numpy as np

# Earth's gravitational parameter
mu = 3.986004418e14


def orbital_elements_to_state(a, e, i, RAAN, omega, nu):

    # Convert angles from degrees to radians
    i = np.radians(i)
    RAAN = np.radians(RAAN)
    omega = np.radians(omega)
    nu = np.radians(nu)

    # 1. Calculate semi-latus rectum
    p = a * (1 - e**2)

    # 2. Calculate position in Perifocal coordinates
    r_mag = p / (1 + e * np.cos(nu))

    r_pqw = np.array([
        r_mag * np.cos(nu),
        r_mag * np.sin(nu),
        0
    ])

    # 3. Calculate velocity in Perifocal coordinates
    v_pqw = np.array([
        -np.sqrt(mu / p) * np.sin(nu),
        np.sqrt(mu / p) * (e + np.cos(nu)),
        0
    ])

    # 4. Create rotation matrix
    R = np.array([

        [
            np.cos(RAAN)*np.cos(omega) - np.sin(RAAN)*np.sin(omega)*np.cos(i),

            -np.cos(RAAN)*np.sin(omega) - np.sin(RAAN)*np.cos(omega)*np.cos(i),

            np.sin(RAAN)*np.sin(i)
        ],

        [
            np.sin(RAAN)*np.cos(omega) + np.cos(RAAN)*np.sin(omega)*np.cos(i),

            -np.sin(RAAN)*np.sin(omega) + np.cos(RAAN)*np.cos(omega)*np.cos(i),

            -np.cos(RAAN)*np.sin(i)
        ],

        [
            np.sin(omega)*np.sin(i),

            np.cos(omega)*np.sin(i),

            np.cos(i)
        ]

    ])

    # 5. Convert into ECI coordinates
    r_eci = R @ r_pqw
    v_eci = R @ v_pqw

    return r_eci, v_eci


# Example input
a = 7000000.0
e = 0.3
i = 45
RAAN = 60
omega = 30
nu = 90


# Call the function
r, v = orbital_elements_to_state(
    a, e, i, RAAN, omega, nu
)


# Print results
print("Position vector (m):")
print(r)

print("\nVelocity vector (m/s):")
print(v)