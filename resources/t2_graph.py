#!/usr/bin/env python3
"""
Generate a graph showing f(t)=t^2 with a tangent at t=1 and a delta triangle.
Outputs to t2 graph.png in the same directory.
"""

import matplotlib.pyplot as plt
import numpy as np

LABEL_SIZE = 14
TICK_SIZE = 12
LEGEND_SIZE = 14
ANNOTATION_SIZE = 14

# Create figure and axis
fig, ax = plt.subplots(1, 1, figsize=(12, 6), dpi=150)

# Function values
t = np.linspace(-1.5, 3.5, 1000)
f_t = t**2

# Tangent at t0 = 1 (x = 1)
t0 = 1.0
f0 = t0**2
m = 2 * t0  # derivative of t^2 at t0
tangent = m * (t - t0) + f0

# Plot function and tangent
ax.plot(t, f_t, color='darkorange', linewidth=2.5, label=r'$f(t)=t^2$', alpha=0.85)
ax.plot(t, tangent, 'b-', linewidth=2.3, label=r'Tangent at $t=1$', alpha=0.8)
ax.scatter([t0], [f0], color='black', s=45, zorder=5)

# Delta triangle on the tangent line
t1 = 3.0
f1_tangent = m * (t1 - t0) + f0

# Triangle sides: horizontal (delta x), vertical (delta y), and hypotenuse (tangent segment)
ax.plot([t0, t1], [f0, f0], color='crimson', linewidth=2.0)
ax.plot([t1, t1], [f0, f1_tangent], color='crimson', linewidth=2.0)
ax.plot([t0, t1], [f0, f1_tangent], color='crimson', linewidth=2.0, alpha=0.9)

# Delta labels with arrows
ax.annotate(
    '',
    xy=(t0, f0 - 0.28),
    xytext=(t1, f0 - 0.28),
    arrowprops=dict(arrowstyle='<->', color='crimson', linewidth=1.5),
)
ax.text((t0 + t1) / 2, f0 - 0.62, r'$\Delta x$', color='crimson', fontsize=ANNOTATION_SIZE, ha='center')

ax.annotate(
    '',
    xy=(t1 + 0.08, f0),
    xytext=(t1 + 0.08, f1_tangent),
    arrowprops=dict(arrowstyle='<->', color='crimson', linewidth=1.5),
)
ax.text(t1 + 0.18, (f0 + f1_tangent) / 2, r'$\Delta y$', color='crimson', fontsize=ANNOTATION_SIZE, va='center')

# Axes, grid, and labels
ax.axhline(y=0, color='k', linewidth=0.8, alpha=0.5)
ax.axvline(x=0, color='k', linewidth=0.8, alpha=0.5)
ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
ax.set_xlabel('t', fontsize=LABEL_SIZE, fontweight='bold')
ax.set_ylabel('f(t)', fontsize=LABEL_SIZE, fontweight='bold')

# Limits and ticks
ax.set_xlim(-1.5, 3.5)
ax.set_ylim(-0.8, 9.5)
ax.set_xticks(np.arange(-1, 4, 1))
ax.set_yticks(np.arange(0, 10, 1))
ax.tick_params(axis='both', labelsize=TICK_SIZE)

ax.legend(loc='upper left', fontsize=LEGEND_SIZE, framealpha=0.95)

plt.tight_layout()
plt.savefig('t2_graph.png', dpi=150, bbox_inches='tight', facecolor='white')
print('Generated: t2 graph.png')
plt.close()
