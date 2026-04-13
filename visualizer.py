from Vector import Vector
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.widgets import Slider

fig, ax = plt.subplots(figsize=(7,5))
plt.subplots_adjust(left=0.2, bottom=0.4)

ax.set_xlim(-10, 10)
ax.set_ylim(-10, 10)
ax.set_aspect('equal')
ax.grid(True)
ax.axhline(y=0, color='k', linewidth=0.5)
ax.axvline(x=0, color='k', linewidth=0.5)

ax_v1_x = plt.axes([0.2, 0.25, 0.7, 0.03])
ax_v1_y = plt.axes([0.2, 0.20, 0.7, 0.03])

slider_v1_x = Slider(ax_v1_x, 'V1 X', -10, 10, valinit=3)
slider_v1_y = Slider(ax_v1_y, 'V1 Y', -10, 10, valinit=5)

ax_v2_x = plt.axes([0.2, 0.13, 0.7, 0.03])
ax_v2_y = plt.axes([0.2, 0.08, 0.7, 0.03])

slider_v2_x = Slider(ax_v2_x, 'V2 X', -10, 10, valinit=4)
slider_v2_y = Slider(ax_v2_y, 'V2 Y', -10, 10, valinit=2)

quiver = ax.quiver([0,0], [0,0], [3,5], [4, 2], angles='xy', scale_units='xy', scale=1, color=['red', 'blue'])

text_box = ax.text(0.02, 0.95, '', transform=ax.transAxes, verticalalignment='top', fontsize=8)

def update(val):
    v1 = Vector(slider_v1_x.val, slider_v1_y.val)
    v2 = Vector(slider_v2_x.val, slider_v2_y.val)
    
    quiver.set_UVC([v1.x, v2.x], [v1.y, v2.y])

    mag1 = v1.magnitude()
    mag2 = v2.magnitude()
    dot_product = v1.dot(v2)
    angle = v1.angle_to(v2)
    cross = v1.cross_2d(v2)

    text = f"V1: ({v1.x:.1f}, {v1.y:.1f} | Mag: {mag1:.2f})\n"
    text += f"V2: ({v2.x:.1f}, {v2.y:.1f} | Mag: {mag2:.2f})\n"
    text += f"More: (Dot: {dot_product:.2f} | Angle: {angle:.1f}° | Cross: {cross:.2f})\n"
    text_box.set_text(text)
    
    fig.canvas.draw_idle()

slider_v1_x.on_changed(update)
slider_v1_y.on_changed(update)
slider_v2_x.on_changed(update)
slider_v2_y.on_changed(update)

update(None)

plt.show()