import numpy as np
import matplotlib.pyplot as plt

# Generate potential range (E)
# x_axis = np.linspace(-1, 1, 1000)
I = np.linspace(-1, 1, 1000)

F = 96485

# def I(z, n, t):
#     return (z*F*n)/t

def E(b, I_0, E_rev):
    return b * np.log10((I)/I_0) - E_rev

# def E(b, z, n, t, I_0, E_rev):
    # return b * np.log10((I(z, n, t))/I_0) - E_rev


# Example polarization curves (just illustrative, not exact electrochemistry)
# Cathodic branch (gray)
cathodic = E(0.4, 1, 0)

# Anodic branch (red) Zinc
# anodic = np.exp(10 * (E + 0.75))
anodic = E(0.4, 100, -0.7168)

# Net current = sum of both branches
net = anodic + cathodic

# Plotting
fig, ax = plt.subplots(figsize=(6, 6))


# Vertical axis at x_axis=0
ax.axhline(0, color='black', linewidth=0.6)
# Vertical axis at x_axis=0
ax.axvline(0, color='black', linewidth=0.6)


ax.plot(I, cathodic, color='gray', linestyle='--', linewidth=1.5)
ax.plot(I, anodic, color='red', linestyle='--', linewidth=1.5)
ax.plot(I, net, color='pink', linewidth=2)


# Set axis limits similar to the image
ax.set_xlim(-1, 1)
ax.set_ylim(-1.25, 0.25)

# Hide top/right spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

# Labels
ax.set_xlabel("E / V vs. SHE")
ax.set_ylabel("Current density (a.u.)")

plt.show()
