import numpy as np
import matplotlib.pyplot as plt

# Lattice parameters
t = 1.0      # hopping
a = 1.0      # lattice spacing

# k-space
k = np.linspace(-np.pi/a, np.pi/a, 1000)

# Dispersion relation
E = -2 * t * np.cos(k * a)

# Band structure
plt.figure()
plt.plot(k, E)
plt.xlabel("k")
plt.ylabel("Energy E(k)")
plt.title("1D Tight-Binding Band Structure")
plt.grid(True)
plt.show()

# Density of States
bins = 100
dos, energy_bins = np.histogram(E, bins=bins, density=True)
energy_centers = 0.5 * (energy_bins[:-1] + energy_bins[1:])

plt.figure()
plt.plot(energy_centers, dos)
plt.xlabel("Energy")
plt.ylabel("Density of States")
plt.title("Density of States: 1D Tight-Binding Model")
plt.grid(True)
plt.show()
