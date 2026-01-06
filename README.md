# Solid-State and Lattice Models

This repository contains classical lattice and many-body models that were treated as a prerequisite for future quantu simulations.  
The focus is on well-motivated models that illustrate band formation, density of states, and collective behavior in interacting systems.

This repository provides the groundwork and intuition for the future quantum lattice Hamiltonians and quantum-circuit–based simulations.


## Contents

### 1. One-Dimensional Tight-Binding Model
- Band structure of a 1D lattice
- Bloch momentum and dispersion relations
- Numerical density of states
- Observation of Van Hove singularities characteristic of one-dimensional systems

### 2. Free-Electron Density of States
- Numerical visualization of the density of states for free electrons
- Comparison across spatial dimensions:
  - 1D: \( g(E) \propto E^{-1/2} \)
  - 2D: constant density of states
  - 3D: \( g(E) \propto \sqrt{E} \)
- Demonstrates the dimensional dependence of phase-space counting

### 3. Two-Dimensional Ising Model
- Monte Carlo simulation using the Metropolis algorithm
- Temperature dependence of magnetization
- Observation of the ferromagnetic–paramagnetic phase transition
- Illustration of collective behavior in interacting many-body systems


## Scope and Intent

The models in this repository are deliberately classical and numerical in nature.  
They are intended to:

- Build intuition for lattice Hamiltonians  
- Develop many-body and statistical mechanics reasoning  
- Establish a foundation for quantum simulation approaches  

Rather than extending further into classical transport or diffusion models, this repository concludes here and transitions toward quantum lattice models and quantum algorithms.

## Notes

Building on the lattice and many-body foundations developed here, my later work focuses on quantum circuits, quantum algorithms, and quantum simulation implementations.