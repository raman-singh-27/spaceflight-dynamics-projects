import numpy as np
import matplotlib.pyplot as plt

y0=1
t0=0
dt=0.1
t=np.arange(0,5+dt,dt)
y=np.zeros(len(t))
y[0]=y0
for i in range(len(t)-1):
    y[i+1] = y[i] + dt*(-y[i])

plt.plot(t, y)
plt.xlabel('Time')
plt.ylabel('y')
plt.title('Euler Integration')
plt.grid(True)
plt.show()



import numpy as np
import matplotlib.pyplot as plt

# Initial conditions
x0 = 0
y0 = 0
v0 = 20
angle = 45  # degrees

theta = np.radians(angle)
vx = v0 * np.cos(theta)
vy = v0 * np.sin(theta)

g = 9.81
dt = 0.01
t_max = 5

# Lists to store results
x_list = [x0]
y_list = [y0]
t_list = [0]

x = x0
y = y0
t = 0

# Euler Integration
while y >= 0 and t < t_max:
    x = x + vx * dt
    y = y + vy * dt
    vy = vy - g * dt
    t = t + dt

    x_list.append(x)
    y_list.append(y)
    t_list.append(t)

# Plot
plt.figure(figsize=(10, 5))
plt.plot(x_list, y_list, 'b-')
plt.xlabel("Horizontal Distance (m)")
plt.ylabel("Vertical Height (m)")
plt.title("Projectile Motion using Euler Method")
plt.grid(True)
plt.axis("equal")
plt.show()


