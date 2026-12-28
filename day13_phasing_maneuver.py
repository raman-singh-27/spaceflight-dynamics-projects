import numpy as np

# Given values
mu = 398600          # km^3/s^2
r0 = 7000            # km
phase_angle = 30     # degrees

# Number of revolutions in phasing orbit
N = 1

# Convert phase angle into radians
phi = np.radians(phase_angle)

# 1. Original circular orbit period
T0 = 2 * np.pi * np.sqrt(r0**3 / mu)

# 2. Time required for phasing
t_phase = (2 * np.pi * N - phi) / (2 * np.pi) * T0

# 3. Phasing orbit period
T_phase = t_phase / N

# 4. Semi-major axis of phasing orbit
a_phase = r0 * (T_phase / T0)**(2/3)

# 5. Apoapsis and periapsis
ra = r0
rp = 2 * a_phase - ra

# 6. Circular velocity
v_circular = np.sqrt(mu / r0)

# 7. Velocity at apoapsis of phasing orbit
v_apoapsis = np.sqrt(mu * (2/r0 - 1/a_phase))

# 8. Delta-v calculations
dv_enter = abs(v_apoapsis - v_circular)
dv_exit = abs(v_circular - v_apoapsis)

dv_total = dv_enter + dv_exit

# 9. Print results
print("----- PHASING MANEUVER RESULTS -----")

print(f"Initial phase angle: {phase_angle} degrees")
print(f"Number of phasing revolutions: {N}")

print(f"\nOriginal orbital period: {T0:.2f} seconds")
print(f"Phasing orbital period: {T_phase:.2f} seconds")
print(f"Time of flight: {t_phase:.2f} seconds")

print(f"\nSemi-major axis: {a_phase:.2f} km")
print(f"Apoapsis radius: {ra:.2f} km")
print(f"Periapsis radius: {rp:.2f} km")

print(f"\nOriginal circular velocity: {v_circular:.4f} km/s")
print(f"Phasing apoapsis velocity: {v_apoapsis:.4f} km/s")

print(f"\nDelta-v to enter: {dv_enter:.4f} km/s")
print(f"Delta-v to exit: {dv_exit:.4f} km/s")
print(f"Total delta-v: {dv_total:.4f} km/s")