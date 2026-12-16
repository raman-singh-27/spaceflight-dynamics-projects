import numpy as np
import matplotlib.pyplot as plt

def f(y):
    return -y

# Initial conditions
y0 = 1.0
dt = 0.5
t_max = 5

t_list = [0]
euler_list = [y0]
rk4_list = [y0]

y_euler = y0
y_rk4 = y0

for i in range(int(t_max/dt)):
    # Euler
    y_euler = y_euler + f(y_euler) * dt
    euler_list.append(y_euler)

    # RK4
    k1 = f(y_rk4)
    k2 = f(y_rk4 + 0.5*dt*k1)
    k3 = f(y_rk4 + 0.5*dt*k2)
    k4 = f(y_rk4 + dt*k3)

    y_rk4 = y_rk4 + (dt/6)*(k1 + 2*k2 + 2*k3 + k4)
    rk4_list.append(y_rk4)

    t_list.append((i+1)*dt)

# Exact solution
exact_list = [np.exp(-t) for t in t_list]

# Plot
plt.plot(t_list, euler_list, 'o-', label="Euler")
plt.plot(t_list, rk4_list, 's-', label="RK4")
plt.plot(t_list, exact_list, 'k--', label="Exact Solution")

plt.xlabel("Time")
plt.ylabel("y")
plt.title("Euler vs RK4 vs Exact")
plt.legend()
plt.grid(True)
plt.show()
