
import numpy as np
import matplotlib.pyplot as plt

# Det er kanskje noe humbug her

FARADAY = 96485
GASS_CONSTTANT = 8.314
pH = 3
x_lim = (-0.6, 1)
y_lim = (-9, 0)
E = np.linspace(x_lim[0], x_lim[1], 1000)

# class Reaction:
#   def __init__(self, E_rev, b, i_0, E_Flade, i_pass):
#     self.E_rev = E_rev
#     self.b = b
#     self.i_0 = i_0
#     self.E_Flade = E_Flade
#     self.i_pass = i_pass

#   def __str__(self):
#     return f"{self.name}({self.age})"
    

metal = {# Oxidation?
    "E_rev" : -0.382,   # V
    "b" : 0.08,       # V/decade
    "i_0" : 10**-6,      # A/cm^2
    "E_Flade" : -0.140,   # V
    # "b_a" : 0.08,       # V/decade
    "i_pass" : 10**-7      # A/cm^2
}
HER = {
    "E_rev" : 0 - 0.0591 * pH,   # V
    "b" : -0.04,       # V/decade
    "i_0" : 10**-6      # A/cm^2
}
ORR = {
    "E_rev" : 1.23 - 0.0591 * pH,   # V
    "b" : -0.12,       # V/decade
    "i_0" : 10**-8,      # A/cm^2
    "c_bulk" : 10**-7,   # mol/cm^3
    "D_O2" : 2.4 * 10**-5 # cm^2/s
}

def i_current_density(E, i_0, E_rev, b):
    return i_0 * 10**((E - E_rev) / b)
def E_potential(b, i, i_0, E_rev):
    return b * np.log10(np.abs(i / i_0)) + E_rev
def i_metal_oxidation(E, E_Flade):
    f1 = lambda E: i_current_density(E, metal["i_0"], metal["E_rev"], metal["b"])
    f2 = lambda E: metal["i_pass"]
    return np.piecewise(E, [E <= E_Flade, E > E_Flade], [f1, f2])

def i_lim(z, D_O2, c_bulk, diffusion_boundary_layer):
    return -(z * FARADAY * D_O2 * c_bulk) / diffusion_boundary_layer
def draw_i_lim(diffusion_boundary_layer):
    i = i_lim(4, ORR["D_O2"], ORR["c_bulk"], diffusion_boundary_layer)
    log_i = np.log10(np.abs(i))
    # print("i", i)
    E_i_ORR = E_potential(ORR["b"], i, ORR["i_0"], ORR["E_rev"])
    # E_i_ORR = ORR["b"] * np.log10(np.abs(i / ORR["i_0"])) + ORR["E_rev"]
    # print(E_i_ORR)
    return [x_lim[0], E_i_ORR], [log_i, log_i]

plt.plot(E, np.log10(np.abs(i_current_density(E, HER["i_0"], HER["E_rev"], HER["b"]))), label='HER')
plt.plot(E, np.log10(np.abs(i_current_density(E, ORR["i_0"], ORR["E_rev"], ORR["b"]))), label='ORR')
plt.plot(E, np.log10(np.abs(i_metal_oxidation(E, metal["E_Flade"]))), label='Metal oxidation')
µm_1 = 10**-3
plt.plot(draw_i_lim(µm_1)[0], draw_i_lim(µm_1)[1], label='1 µm', linestyle='dashed')
µm_50 = 50 * 10**-3
plt.plot(draw_i_lim(µm_50)[0], draw_i_lim(µm_50)[1], label='50 µm', linestyle='dashed')
mm_1 = 10**-0
plt.plot(draw_i_lim(mm_1)[0], draw_i_lim(mm_1)[1], label='1 mm', linestyle='dashed')

E_corr_µm_1 = E_potential(ORR["b"], -3, ORR["i_0"], -1.01)
print("E_corr, 1 µm", E_corr_μm_1)


plt.ylim(y_lim[0], y_lim[1])

plt.xlabel('Potential (V vs ref)')
plt.ylabel('Current density log10 i')
plt.title('Evans Diagram (Anodic & Cathodic Polarization)')
plt.grid(True, linestyle='--', linewidth=0.5)
plt.legend(loc='upper right')
plt.tight_layout()
plt.show()
