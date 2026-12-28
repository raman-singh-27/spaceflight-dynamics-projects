
import numpy as np

# Earth's gravitational parameter
mu = 398600  # km^3/s^2

# 1. Define orbit radii
r1 = 7000       # Initial circular orbit (km)
r2 = 105000     # Final circular orbit (km)
rb = 210000     # Intermediate apoapsis (km)


# 2. Initial circular orbit velocity
v1 = np.sqrt(mu / r1)

# 3. Final circular orbit velocity
v2 = np.sqrt(mu / r2)


# 4. First transfer ellipse (r1 to rb)
a1 = (r1 + rb) / 2

v_a1 = np.sqrt(mu * (2/r1 - 1/a1))
v_b1 = np.sqrt(mu * (2/rb - 1/a1))


# 5. Second transfer ellipse (rb to r2)
a2 = (rb + r2) / 2

v_b2 = np.sqrt(mu * (2/rb - 1/a2))
v_a2 = np.sqrt(mu * (2/r2 - 1/a2))


# 6. Calculate three delta-v burns
dv1 = abs(v_a1 - v1)

dv2 = abs(v_b2 - v_b1)

dv3 = abs(v2 - v_a2)


# 7. Total delta-v
dv_total = dv1 + dv2 + dv3


# 8. Calculate time of flight
t1 = np.pi * np.sqrt(a1**3 / mu)

t2 = np.pi * np.sqrt(a2**3 / mu)

t_total = t1 + t2

# Convert seconds into days
time_days = t_total / 86400


# 9. Print results
print("BI-ELLIPTIC TRANSFER RESULTS")

print("\nOrbital Radii:")
print("Initial orbit:", r1, "km")
print("Final orbit:", r2, "km")
print("Intermediate apoapsis:", rb, "km")

print("\nDelta-v Burns:")
print("First burn:", round(dv1, 4), "km/s")
print("Second burn:", round(dv2, 4), "km/s")
print("Third burn:", round(dv3, 4), "km/s")

print("\nTotal Delta-v:")
print(round(dv_total, 4), "km/s")

print("\nTime of Flight:")
print("First ellipse:", round(t1/86400, 3), "days")
print("Second ellipse:", round(t2/86400, 3), "days")
print("Total time:", round(time_days, 3), "days")