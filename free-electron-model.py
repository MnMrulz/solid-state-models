'''
This file contains plots for Density of States in 1D, 2D, 3D
It is meant to be extended to Fermi energy, occupation at T=0 and T!=0 as well
'''
import numpy as np
import matplotlib.pyplot as plt

# Energy range
E = np.linspace(0.01, 10, 1000)

# Density of states (up to constants)
dos_1d = 1 / np.sqrt(E)        # g(E) ~ E^{-1/2}
dos_2d = np.ones_like(E)       # g(E) ~ constant
dos_3d = np.sqrt(E)            # g(E) ~ E^{1/2}

# Normalize for comparison
dos_1d = dos_1d / np.max(dos_1d)
dos_2d = dos_2d / np.max(dos_2d)
dos_3d = dos_3d / np.max(dos_3d)

# Plot DOS
plt.figure()
plt.plot(E, dos_1d, label="1D")
plt.plot(E, dos_2d, label="2D")
plt.plot(E, dos_3d, label="3D")

plt.xlabel("Energy E")
plt.ylabel("Normalized Density of States")
plt.title("Free Electron Density of States in Different Dimensions")
plt.legend()
plt.grid(True)
plt.show()
