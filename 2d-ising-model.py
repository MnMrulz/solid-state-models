# I have use Monte Carlo method to simulate this
import numpy as np
import matplotlib.pyplot as plt

# Lattice size
L = 20
N = L * L

# Coupling constant
J = 1.0

# Monte Carlo parameters
n_steps = 5000
equil_steps = 1000

# Temperature range
T_values = np.linspace(1.5, 3.5, 20)

def initialize_lattice(L):
    return np.random.choice([-1, 1], size=(L, L))

def delta_energy(lattice, i, j):
    s = lattice[i, j]
    neighbors = (
        lattice[(i+1) % L, j] +
        lattice[(i-1) % L, j] +
        lattice[i, (j+1) % L] +
        lattice[i, (j-1) % L]
    )
    return 2 * J * s * neighbors

def monte_carlo_step(lattice, beta):
    for _ in range(N):
        i = np.random.randint(0, L)
        j = np.random.randint(0, L)
        dE = delta_energy(lattice, i, j)

        if dE <= 0 or np.random.rand() < np.exp(-beta * dE):
            lattice[i, j] *= -1

def magnetization(lattice):
    return np.abs(np.sum(lattice)) / N

magnetizations = []

for T in T_values:
    lattice = initialize_lattice(L)
    beta = 1.0 / T

    # Equilibration
    for _ in range(equil_steps):
        monte_carlo_step(lattice, beta)

    # Measurement
    M_sum = 0.0
    for _ in range(n_steps):
        monte_carlo_step(lattice, beta)
        M_sum += magnetization(lattice)

    magnetizations.append(M_sum / n_steps)

# Plot magnetization vs temperature
plt.figure()
plt.plot(T_values, magnetizations, marker='o')
plt.axvline(2.27, linestyle='--', label="Tc ≈ 2.27")
plt.xlabel("Temperature T")
plt.ylabel("⟨|M|⟩")
plt.title("2D Ising Model: Magnetization vs Temperature")
plt.legend()
plt.grid(True)
plt.show()
