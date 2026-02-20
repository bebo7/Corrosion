import numpy as np
import matplotlib.pyplot as plt

# Parameters (arbitrary but reasonable values)
# Tafel slopes (V/decade)
ba = 0.12   # anodic slope (Zn dissolution)
bc = -0.10  # cathodic slope (H+ reduction)

# Exchange current densities (A/cm^2)
io_a = 1e-6  # for Zn dissolution
io_c = 1e-4  # for H+ reduction

# Equilibrium potentials (V vs SHE)
Ea_eq = -0.76  # Zn/Zn2+
Ec_eq = 0.00   # H+/H2

# Current density range
i = np.logspace(-1, 1, 1000)

# Tafel equations for overpotentials
# η = b * log10(i/io)
Ea = Ea_eq + ba * np.log10(i/io_a)
Ec = Ec_eq + bc * np.log10(i/io_c)

# Plot
plt.figure(figsize=(8,6))
plt.plot(i, Ea, label="Anodic (Zn → Zn²⁺)", color='red')
plt.plot(i, Ec, label="Cathodic (2H⁺ → H₂)", color='blue')

# Find intersection (approximate corrosion potential)
def find_intersection(Ea, Ec, i):
    diff = np.abs(Ea - Ec)
    idx = np.argmin(diff)
    return i[idx], Ea[idx]

icorr, Ecorr = find_intersection(Ea, Ec, i)
plt.scatter(icorr, Ecorr, color='black', zorder=5, label=f"E_corr={Ecorr:.2f} V\ni_corr={icorr:.1e} A/cm²")

plt.xlabel("Current density (A/cm²)")
plt.ylabel("Potential (V vs SHE)")
plt.title("Evans Diagram of Zinc in Acid")
plt.legend()
plt.grid(True, which="both", ls="--", alpha=0.6)
plt.show()
