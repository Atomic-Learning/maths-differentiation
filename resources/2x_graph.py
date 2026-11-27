#!/usr/bin/env python3
"""
Generate a graph showing f(x)=2x and its derivative f'(x)=2.
Outputs to 2x graph.png in the same directory.
"""

import matplotlib.pyplot as plt
import numpy as np

LABEL_SIZE = 14
TICK_SIZE = 12
LEGEND_SIZE = 14

# Create figure and axis
fig, ax = plt.subplots(1, 1, figsize=(12, 6), dpi=150)

# Generate x values
x = np.linspace(-6, 6, 1000)
f_x = 2 * x
df_dx = np.full_like(x, 2.0)

# Plot the function and its derivative
ax.plot(x, f_x, color='darkorange', linewidth=2.5, label=r'$f(x)=2x$', alpha=0.8)
ax.plot(x, df_dx, 'b-', linewidth=2.5, label=r"$f'(x)=2$", alpha=0.8)

# Axes lines
ax.axhline(y=0, color='k', linewidth=0.8, alpha=0.5)
ax.axvline(x=0, color='k', linewidth=0.8, alpha=0.5)

# Grid
ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)

# Labels
ax.set_xlabel('x', fontsize=LABEL_SIZE, fontweight='bold')
ax.set_ylabel('y', fontsize=LABEL_SIZE, fontweight='bold')

# Ticks and limits
ax.set_xticks(np.arange(-6, 7, 1))
ax.set_yticks(np.arange(-12, 13, 2))
ax.tick_params(axis='both', labelsize=TICK_SIZE)
ax.set_xlim(-6, 6)
ax.set_ylim(-12, 12)

# Legend
ax.legend(loc='upper left', fontsize=LEGEND_SIZE, framealpha=0.95)

plt.tight_layout()
plt.savefig('2x graph.png', dpi=150, bbox_inches='tight', facecolor='white')
print('Generated: 2x graph.png')
plt.close()
