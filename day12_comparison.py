import numpy as np
import matplotlib.pyplot as plt

# Earth's gravitational parameter
mu = 398600  # km^3/s^2

# 1. Define orbit radii
r1 = 7000
r2 = 105000
rb = 210000


# =====================================
# HOHMANN TRANSFER
# =====================================

# Initial and final circular velocities
v1 = np.sqrt(mu / r1)
v2 = np.sqrt(mu / r2)

# Semi-major axis of Hohmann ellipse
a_h = (r1 + r2) / 2

# Velocity at initial orbit
v_h1 = np.sqrt(mu * (2/r1 - 1/a_h))

# Velocity at final orbit
v_h2 = np.sqrt(mu * (2/r2 - 1/a_h))

# Two burns
dv_h1 = abs(v_h1 - v1)
dv_h2 = abs(v2 - v_h2)

# Total delta-v
dv_hohmann = dv_h1 + dv_h2

# Time of flight
t_hohmann = np.pi * np.sqrt(a_h**3 / mu)


# =====================================
# BI-ELLIPTIC TRANSFER
# =====================================

# First transfer ellipse
a1 = (r1 + rb) / 2

v_a1 = np.sqrt(mu * (2/r1 - 1/a1))
v_b1 = np.sqrt(mu * (2/rb - 1/a1))

# Second transfer ellipse
a2 = (rb + r2) / 2

v_b2 = np.sqrt(mu * (2/rb - 1/a2))
v_c2 = np.sqrt(mu * (2/r2 - 1/a2))

# Three burns
dv_b1 = abs(v_a1 - v1)
dv_b2 = abs(v_b2 - v_b1)
dv_b3 = abs(v2 - v_c2)

# Total delta-v
dv_bi = dv_b1 + dv_b2 + dv_b3

# Time of flight
t1 = np.pi * np.sqrt(a1**3 / mu)
t2 = np.pi * np.sqrt(a2**3 / mu)

t_bi = t1 + t2


# =====================================
# COMPARISON TABLE
# =====================================

print("\n========= TRANSFER COMPARISON =========")

print(f"{'Parameter':<25}{'Hohmann':<18}{'Bi-Elliptic'}")
print("-" * 60)

print(f"{'Total Delta-v (km/s)':<25}{dv_hohmann:<18.4f}{dv_bi:.4f}")

print(f"{'Flight Time (days)':<25}"
      f"{t_hohmann/86400:<18.3f}{t_bi/86400:.3f}")

print("-" * 60)

print("\nDelta-v Savings:")
print(f"{dv_hohmann - dv_bi:.4f} km/s")

print("\nTime Difference:")
print(f"{(t_bi - t_hohmann)/86400:.3f} days")