import matplotlib
matplotlib.use("Qt5Agg")
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

dt = 0.05
length = 5
g = 9.81

theta = 1
angularVelocity = 0

x = length * np.sin(theta)
y = -length * np.cos(theta)

fig, ax = plt.subplots()
ax.set_xlim(-10, 10)
ax.set_ylim(-10, 10)
ax.set_xlabel("x")
ax.set_ylabel("Altura (m)")
ax.grid(True)
ax.set_aspect('equal')

line, = ax.plot([0, x], [0, y], lw=2)
point, = ax.plot(x, y, marker='o')

def update(frame):

    global theta, angularVelocity

    acceleration = -(g / length) * np.sin(theta)

    angularVelocity += acceleration * dt
    theta += angularVelocity * dt

    x = length * np.sin(theta)
    y = -length * np.cos(theta)

    line.set_data([0, x], [0, y])
    point.set_data([x], [y])

    return line, point

ani = animation.FuncAnimation(fig, update, frames=500, interval=20)

plt.show()