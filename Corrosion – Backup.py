
import numpy as np
import matplotlib.pyplot as plt

FARADAY = 96485
GASS_CONSTANT = 8.314
KELVIN = 273

pH = 4 # pH
temp_celsius = 25 # Celsius
exposed_area = 1 # m^2

temperature = KELVIN + temp_celsius # Kelvin
x_lim = (-1, 1)
y_lim = (-9, 5)
E = np.linspace(x_lim[0], x_lim[1], 1000)

diffusion_boundary_layer = 100e-6 # m


E_rev_HER = 0 - (GASS_CONSTANT * temperature)/(2 * FARADAY) * 2 * pH
E_rev_ORR = 1.23 - (GASS_CONSTANT * temperature)/(4 * FARADAY) * 4 * pH

def log(value):
   return np.log10(np.abs(value))

class Graph:
  def __init__(self,
            label = None,
            linspace_x = None,
            linspace_y = None
        ):
    self.label = label
    self.linspace_x = linspace_x
    self.linspace_y = linspace_y

class Metal:
  def __init__(self,
            label = None,
            E_standard = None,      # V
            E_rev = None,           # V
            b = None,               # V/decade
            b_H2 = None,               # V/decade
            b_O2 = None,               # V/decade
            i_0 = None,             # A/m^2
            i_0_H2 = None,          # A/m^2
            i_0_O2 = None,          # A/m^2
            E_Flade = None,         # V
            i_pass = None,          # A/m^2
            c_bulk_O2 = None,          # mol/m^3
            D = 2.4e-9,               # m^2/s
            z = None,
            pH = pH
        ):
    self.label = label
    self.E_standard = E_standard
    if (label == "HER" or label == "ORR") and E_rev == None:
       self.E_rev = E_standard - (GASS_CONSTANT * temperature)/(2 * FARADAY) * 2 * pH
    else:
        self.E_rev = E_rev
    self.b = b
    self.b_H2 = b_H2
    self.b_O2 = b_O2
    self.i_0 = i_0
    self.i_0_H2 = i_0_H2
    self.i_0_O2 = i_0_O2
    self.E_Flade = E_Flade
    self.i_pass = i_pass
    self.c_bulk_O2 = c_bulk_O2
    self.D = D
    self.z = z

#   def reduction_potential(self, pH = pH):
#     return self.E_standard - (GASS_CONSTANT * temperature)/(self.z * FARADAY) * 2 * pH

# Two fantasy metals
Ma = Metal(label = "Ma", E_rev = -0.6, b = 0.06, b_H2 = -0.06, b_O2 = -0.12, i_0 = 1e-4, i_0_H2 = 2e-5, i_0_O2 = 1e-5, c_bulk_O2 = 0.2)
Mb = Metal(label = "Mb", E_rev = -0.1, b = 0.07, b_H2 = -0.06, b_O2 = -0.12, i_0 = 1e-4, i_0_H2 = 1e-8, i_0_O2 = 1e-7, c_bulk_O2 = 0.2)

# H2 = Metal(label = "HER", E_standard = 0, z = 2, b =-0.06)
# O2 = Metal(label = "ORR", E_standard = 1.23, c_bulk_O2 = 0.2, D = 2.4e-9, z = 4, b =-0.12)

def reduction_potential(metal, T, z, a_prod, a_reac):
    return metal.E_standard - (GASS_CONSTANT * T)/(z * FARADAY) * np.log10(a_prod/a_reac)

# Viser feil HER og ORR
def i_current_density(E, b, i_0, E_rev):
    return i_0 * 10**((E - E_rev) / b)
def E_potential(i, b, i_0, E_rev):
    return b * np.log10(np.abs(i / i_0)) + E_rev

def i_HER(E, metal):
    # return metal.i_0_H2 * 10**((E - E_rev_HER) / metal.b_H2)
    return i_current_density(E, metal.b_H2, metal.i_0_H2, E_rev_HER)
def i_ORR(E, metal):
    # return metal.i_0_O2 * 10**((E - E_rev_ORR) / metal.b_O2)
    return i_current_density(E, metal.b_O2, metal.i_0_O2, E_rev_ORR)


def i_metal_oxidation(E, metal):
    active = lambda E: i_current_density(E, metal.b, metal.i_0, metal.E_rev)
    passive = lambda E: metal.i_pass
    if metal.i_pass == None or metal.E_flade == None:
       return active(E)
    else:
        return np.piecewise(E, [E <= metal.E_Flade, E > metal.E_Flade], [active, passive])

# def i_lim(metal, diffusion_boundary_layer):
#     return -(4 * FARADAY * metal.D * metal.c_bulk_O2) / diffusion_boundary_layer

# def draw_i_lim(metal, diffusion_boundary_layer):
#     i = i_lim(metal, diffusion_boundary_layer)
#     log_i = np.log10(np.abs(i))
#     # print("i", i)
#     # E_i_ORR = E_potential(i, metal)
#     E_i_ORR = metal.b_O2 * np.log10(np.abs(i / metal.i_0_O2)) + E_rev_ORR
#     # E_i_ORR = ORR["b"] * np.log10(np.abs(i / ORR["i_0"])) + ORR["E_rev"]
#     # print(E_i_ORR)
#     return [x_lim[0], E_i_ORR], [log_i, log_i]

def i_lim(E, metal, diffusion_boundary_layer):
    i =-(4 * FARADAY * metal.D * metal.c_bulk_O2) / diffusion_boundary_layer
    diffusion = lambda E: i
    not_diffusion = lambda E: i_ORR(E, metal)

    # E_i_ORR = E_potential(i, metal)
    E_i_ORR = metal.b_O2 * np.log10(np.abs(i / metal.i_0_O2)) + E_rev_ORR

    return np.piecewise(E, [E <= E_i_ORR, E > E_i_ORR], [diffusion, not_diffusion])


# def inersection(X, f1, f2):
#     tolerance = 0
#     while True:
#         for x in range(len(X)-1):
#             if (f1[x] <= f2[x] - tolerance) or (f1[x] >= f2[x] + tolerance):
#                 return X[x], f1[x]
#         tolerance = tolerance + 0.0001




def plot_metal(metal, diffusion_boundary_layer, linestyle='solid'):
    plt.plot(E, np.log10(np.abs(i_HER(E, metal))), label=f"HER$_{{{metal.label}}}$", linestyle=linestyle, color='tab:blue')
    plt.plot(E, np.log10(np.abs(i_lim(E, metal, diffusion_boundary_layer))), label=f"ORR$_{{{metal.label}}}$", linestyle=linestyle, color='tab:orange')
    # plt.plot(E, np.log10(np.abs(i_ORR(E, metal))), label="ORR")
    plt.plot(E, np.log10(np.abs(i_metal_oxidation(E, metal))), label=metal.label, linestyle=linestyle, color='tab:gray')
    # plt.plot(draw_i_lim(metal, diffusion_boundary_layer)[0], draw_i_lim(metal, diffusion_boundary_layer)[1], color='tab:orange', label='100 µm', linestyle='dashed')
    print(linestyle)
    # print(f"Intersection of HER and {metal.label}", inersection(E, np.log10(np.abs(i_HER(E, metal))), np.log10(np.abs(i_metal_oxidation(E, metal)))))
    # print(f"Intersection of HER and {metal.label}", np.intersect1d(np.abs(i_HER(E, metal)), np.abs(i_metal_oxidation(E, metal))))

    # plt.plot(E, np.log10(np.abs(i_metal_oxidation(E, Mb))), label=Mb.label)

    # E_corr_µm_1 = E_potential(O2.b, -3, O2.i_0, -1.01)
    # print("E_corr, 1 µm", E_corr_μm_1)


def plot_galvanic(metal1, metal2, diffusion_boundary_layer):
    plot_metal(metal1, diffusion_boundary_layer)
    plot_metal(metal2, diffusion_boundary_layer, linestyle='dashed')

def show_plot():
    plt.ylim(y_lim[0], y_lim[1])
    plt.xlabel('Potential (V vs ref)')
    plt.ylabel('Current density log10 i')
    plt.title('Evans Diagram (Anodic & Cathodic Polarization)')
    plt.grid(True, linestyle='--', linewidth=0.5)
    plt.legend(loc='upper right')
    plt.tight_layout()
    plt.show()

# plot_metal(Ma, diffusion_boundary_layer)
# show_plot()
# plot_metal(Mb, diffusion_boundary_layer)
# show_plot()


plot_galvanic(Ma, Mb, diffusion_boundary_layer)
show_plot()
