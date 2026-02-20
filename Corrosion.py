
import numpy as np
import matplotlib.pyplot as plt

FARADAY = 96485
GASS_CONSTANT = 8.314
KELVIN = 273

pH = 8 # pH
temp_celsius = 25 # Celsius
exposed_area = 1 # m^2

temperature = KELVIN + temp_celsius # Kelvin
x_lim = (-1, 1)
y_lim = (1e-10, 1e8)
E = np.linspace(x_lim[0], x_lim[1], 1000)

diffusion_boundary_layer = 1e-3 # m


analysis = np.array([
    np.array([0, 10, 20]),          # Days after startup
    np.array([8, 8, 1]),            # pH
    np.array([1e-3, 1e-1, 1e1]),    # c_Ni mol/m^3
    np.array([1e-3, 1e2, 1e2]),     # c_Cl mol/m^3
    np.array([1e-1, 1e-1, 1e-1])    # c_O2 mol/m^3
])


E_rev_HER = 0 - (GASS_CONSTANT * temperature)/(2 * FARADAY) * 2 * pH * np.log(10)
E_rev_ORR = 1.23 - (GASS_CONSTANT * temperature)/(4 * FARADAY) * 4 * pH * np.log(10)

def log(value):
   return np.log10(np.abs(value))

class Graph:
    def __init__(self,
                label = 'Unassigned',
                linspace_x = None,
                linspace_y = None
            ):
        self.label = label
        self.linspace_x = linspace_x
        self.linspace_y = linspace_y

    def plot_log(self, linestyle, color, alpha=1):
        plt.plot(self.linspace_x, log(self.linspace_y), label=self.label, linestyle=linestyle, color=color, alpha=alpha)
    def plot_abs(self, linestyle, color, alpha=1):
        plt.plot(self.linspace_x, np.abs(self.linspace_y), label=self.label, linestyle=linestyle, color=color, alpha=alpha)
    def plot(self, linestyle, color, alpha=1):
        plt.plot(self.linspace_x, self.linspace_y, label=self.label, linestyle=linestyle, color=color, alpha=alpha)

    # Does not intersect properly
    def intersect_with(self, graph, increment_tolerance=0.0001):
        # y1 = f1(x)
        # y2 = f2(x)

        # Find intersection points
        # Solve f1(x) - f2(x) = 0
        diff = log(self.linspace_y) - log(graph.linspace_y)
        # print(diff)
        # for index in diff:
        #     if index == 0:
        #         return index
        sign_changes = np.where(np.diff(np.sign(diff)))[0]

        # Approximate intersection x by midpoint of interval with sign change
        x_intersections = []
        y_intersections = []

        for index in sign_changes:
            x_int = (self.linspace_x[index] + self.linspace_x[index+1]) / 2
            y_int = (self.linspace_y[index] + self.linspace_y[index+1]) / 2
            x_intersections.append(x_int)
            y_intersections.append(y_int)
        return log(x_intersections), log(y_intersections)

        # tolerance = 0
        # smallest_linspace = None
        # if len(self.linspace_x) < len(graph.linspace_x):
        #     smallest_linspace = self.linspace_x
        # else:
        #     smallest_linspace = graph.linspace_x
        # while True:
        #     for x in range(len(smallest_linspace)-1):
        #         if (self.linspace_y[x] >= graph.linspace_y[x] - tolerance) and (self.linspace_y[x] <= graph.linspace_y[x] + tolerance):
        #             return [self.linspace_x[x], self.linspace_y[x]]
        #     if tolerance == 10:
        #         break
        #     tolerance = tolerance + increment_tolerance

class Metal:
  def __init__(self,
            label = None,
            ref = 'ref',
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
            c_bulk = None,          # mol/m^3
            c_bulk_O2 = None,          # mol/m^3
            c_bulk_Cl = None,          # mol/m^3
            D_O2 = 2.4e-9,               # m^2/s
            z = None,
            pH = pH
        ):
    self.label = label
    self.ref = ref
    self.E_standard = E_standard
    if E_standard != None and E_rev == None:
       self.E_rev = E_standard - (GASS_CONSTANT * temperature)/(z * FARADAY) * np.log(10) * np.log10(1/c_bulk)
    else:
        self.E_rev = E_rev
    self.b = b
    self.b_H2 = b_H2
    self.b_O2 = b_O2
    self.i_0 = i_0
    self.i_0_H2 = i_0_H2
    self.i_0_O2 = i_0_O2
    self.E_Flade = E_Flade # To HER
    self.i_pass = i_pass
    self.c_bulk = c_bulk
    self.c_bulk_O2 = c_bulk_O2
    self.c_bulk_Cl = c_bulk_Cl
    self.D_O2 = D_O2
    self.z = z

#   def reduction_potential(self, pH = pH):
#     return self.E_standard - (GASS_CONSTANT * temperature)/(self.z * FARADAY) * 2 * np.log(10) * pH?

# Two fantasy metals in SI units
Ma = Metal(label = "Ma", E_rev = -0.6, b = 0.06, b_H2 = -0.06, b_O2 = -0.12, i_0 = 1e-4, i_0_H2 = 2e-5, i_0_O2 = 1e-5, c_bulk_O2 = 0.2)
Mb = Metal(label = "Mb", E_rev = -1, b = 0.07, b_H2 = -0.06, b_O2 = -0.12, i_0 = 1e-4, i_0_H2 = 1e-8, i_0_O2 = 1e-7, c_bulk_O2 = 0.2)
Ni_0 = Metal(label = "Ni", E_standard = -0.257, E_rev = -0.434, b = 0.12, b_H2 = -0.06, b_O2 = -0.12, i_0 = 1e-1, i_0_H2 = 2e-1, i_0_O2 = 1e-3, i_pass = 1e-2, E_Flade=-0.5, c_bulk_O2 = 1e-1)
Ni_10 = Metal(label = "Ni", E_standard = -0.257, E_rev = -0.375, b = 0.12, b_H2 = -0.06, b_O2 = -0.12, i_0 = 1e-1, i_0_H2 = 2e-1, i_0_O2 = 1e-3, i_pass = 1e-2, E_Flade=-0.5, c_bulk_O2 = 1e-1)
Ni_20 = Metal(label = "Ni", E_standard = -0.257, E_rev = -0.316, b = 0.12, b_H2 = -0.06, b_O2 = -0.12, i_0 = 1e-1, i_0_H2 = 2e-1, i_0_O2 = 1e-3, i_pass = 1e-2, E_Flade=-0.05, c_bulk_O2 = 1e-1)

# H2 = Metal(label = "HER", E_standard = 0, z = 2, b =-0.06)
# O2 = Metal(label = "ORR", E_standard = 1.23, c_bulk_O2 = 0.2, D_O2 = 2.4e-9, z = 4, b =-0.12)

def reduction_potential(metal, T, z, a_prod, a_reac):
    return metal.E_standard - (GASS_CONSTANT * T)/(z * FARADAY) * np.log(10) * np.log10(a_prod/a_reac)

# Viser feil HER og ORR
def i_current_density(E, b, i_0, E_rev):
    return i_0 * 10**((E - E_rev) / b)
def E_potential(i, b, i_0, E_rev):
    return b * log(i / i_0) + E_rev

def i_HER(E, metal):
    # return metal.i_0_H2 * 10**((E - E_rev_HER) / metal.b_H2)
    return i_current_density(E, metal.b_H2, metal.i_0_H2, E_rev_HER)
def i_ORR(E, metal):
    # return metal.i_0_O2 * 10**((E - E_rev_ORR) / metal.b_O2)
    return i_current_density(E, metal.b_O2, metal.i_0_O2, E_rev_ORR)


def i_metal_oxidation(E, metal):
    active = lambda E: i_current_density(E, metal.b, metal.i_0, metal.E_rev)
    passive = lambda E: metal.i_pass
    if metal.i_pass == None or metal.E_Flade == None:
       return active(E)
    else:
        return np.piecewise(E, [E <= metal.E_Flade, E > metal.E_Flade], [active, passive])

# def i_lim(metal, diffusion_boundary_layer):
#     return -(4 * FARADAY * metal.D_O2 * metal.c_bulk_O2) / diffusion_boundary_layer

# def draw_i_lim(metal, diffusion_boundary_layer):
#     i = i_lim(metal, diffusion_boundary_layer)
#     log_i = log(i))
#     # print("i", i)
#     # E_i_ORR = E_potential(i, metal)
#     E_i_ORR = metal.b_O2 * np.log10(np.abs(i / metal.i_0_O2)) + E_rev_ORR
#     # E_i_ORR = ORR["b"] * np.log10(np.abs(i / ORR["i_0"])) + ORR["E_rev"]
#     # print(E_i_ORR)
#     return [x_lim[0], E_i_ORR], [log_i, log_i]

def i_lim(E, metal, diffusion_boundary_layer = None):
    i =-(4 * FARADAY * metal.D_O2 * metal.c_bulk_O2) / diffusion_boundary_layer
    diffusion = lambda E: i
    not_diffusion = lambda E: i_ORR(E, metal)

    # E_i_ORR = E_potential(i, metal)
    E_i_ORR = metal.b_O2 * log(i / metal.i_0_O2) + E_rev_ORR

    # Transpassiveness

    if diffusion_boundary_layer == None:
       return not_diffusion(E)
    else:
        return np.piecewise(E, [E <= E_i_ORR, E > E_i_ORR], [diffusion, not_diffusion])

def power_of_element(molarity):
    return -np.log10(molarity*1e-3) # Needs to be in mol/L

def E_pitting(pCl, a=0.4, b=0.075):
    return a + b * pCl



# def inersection(X, f1, f2):
#     tolerance = 0
#     while True:
#         for x in range(len(X)-1):
#             if (f1[x] <= f2[x] - tolerance) or (f1[x] >= f2[x] + tolerance):
#                 return X[x], f1[x]
#         tolerance = tolerance + 0.0001




def plot_metal(metal, diffusion_boundary_layer, linestyle='solid', alpha=0.25):
    HER_graph = Graph(label="HER", linspace_x=E, linspace_y=i_HER(E, metal))
    # plt.plot(HER_graph.linspace_x, log(HER_graph.linspace_y), label=f"HER$_{{{metal.label}}}$", linestyle=linestyle, color='tab:blue', alpha=alpha)
    HER_graph.plot_abs(linestyle=linestyle, color='tab:blue', alpha=alpha)
    ORR_graph = Graph(label="ORR", linspace_x=E, linspace_y=i_lim(E, metal, diffusion_boundary_layer))
    # plt.plot(ORR_graph.linspace_x, log(ORR_graph.linspace_y), label=f"ORR$_{{{metal.label}}}$", linestyle=linestyle, color='tab:orange', alpha=alpha)
    ORR_graph.plot_abs(linestyle=linestyle, color='tab:orange', alpha=alpha)
    # plt.plot(E, log(i_ORR(E, metal))), label="ORR")
    metal_graph = Graph(label=metal.label, linspace_x=E, linspace_y=i_metal_oxidation(E, metal))
    # plt.plot(metal_graph.linspace_x, log(metal_graph.linspace_y), label=metal.label, linestyle=linestyle, color='tab:gray')
    metal_graph.plot_abs(linestyle=linestyle, color='tab:gray')
    # plt.plot(draw_i_lim(metal, diffusion_boundary_layer)[0], draw_i_lim(metal, diffusion_boundary_layer)[1], color='tab:orange', label='100 µm', linestyle='dashed')
    
    # Don't need this net for most cases
    i_net = ORR_graph.linspace_y-np.abs(HER_graph.linspace_y)
    i_net_graph = Graph(label=f"net$_{{{metal.label}}}$", linspace_x=E, linspace_y=i_net)
    # plt.plot(i_net_graph.linspace_x, log(i_net_graph.linspace_y), label=i_net_graph.label, linestyle=linestyle, color='tab:pink')
    i_net_graph.plot_abs(linestyle=linestyle, color='tab:pink')

    # Does not intersect properly
    # print(metal_graph.intersect_with(i_net_graph))
    # plt.scatter(metal_graph.intersect_with(i_net_graph, increment_tolerance=0.1)[0], metal_graph.intersect_with(i_net_graph, increment_tolerance=1e-3)[1], marker="x")
    
    # print(f"Intersection of HER and {metal.label}", inersection(E, np.log10(np.abs(i_HER(E, metal))), np.log10(np.abs(i_metal_oxidation(E, metal)))))
    # print(f"Intersection of HER and {metal.label}", np.intersect1d(np.abs(i_HER(E, metal)), np.abs(i_metal_oxidation(E, metal))))

    # plt.plot(E, np.log10(np.abs(i_metal_oxidation(E, Mb))), label=Mb.label)

    # E_corr_µm_1 = E_potential(O2.b, -3, O2.i_0, -1.01)
    # print("E_corr, 1 µm", E_corr_μm_1)


def plot_galvanic(metal1, metal2, diffusion_boundary_layer):
    plot_metal(metal1, diffusion_boundary_layer)
    plot_metal(metal2, diffusion_boundary_layer, linestyle='dashed')

def show_plot(metal, y_scale='log'):
    plt.ylim(y_lim[0], y_lim[1])
    plt.xlabel(f'Potential (V vs {metal.ref})')
    plt.ylabel('Current density i [$A/m^2$]')
    plt.title('Evans Diagram (Anodic & Cathodic Polarization)')
    plt.yscale(y_scale)
    plt.grid(True, linestyle='--', linewidth=0.5)
    plt.legend(loc='upper right')
    plt.tight_layout()
    plt.show()

plot_metal(Ni_0, diffusion_boundary_layer)
plot_metal(Ni_10, diffusion_boundary_layer, linestyle='--')
# show_plot()
# Needs to be a different pH
pH = 1
E_rev_HER = 0 - (GASS_CONSTANT * temperature)/(2 * FARADAY) * 2 * pH * np.log(10)
E_rev_ORR = 1.23 - (GASS_CONSTANT * temperature)/(4 * FARADAY) * 4 * pH * np.log(10)
plot_metal(Ni_20, diffusion_boundary_layer, linestyle='-.')
show_plot(Ni_0)




# pH = 8
# E_rev_HER = 0 - (GASS_CONSTANT * temperature)/(2 * FARADAY) * 2 * pH * np.log(10)
# E_rev_ORR = 1.23 - (GASS_CONSTANT * temperature)/(4 * FARADAY) * 4 * pH * np.log(10)

# Ni_0 = Metal(label = "Ni", E_standard = -0.257, E_rev = -0.434, b = 0.12, b_H2 = -0.06, b_O2 = -0.12, i_0 = 1e-1, i_0_H2 = 2e-1, i_0_O2 = 1e-3, i_pass = 1e-2, E_Flade=0.8, c_bulk_O2 = 1e-1)
# Ni_10 = Metal(label = "Ni", E_standard = -0.257, E_rev = -0.375, b = 0.12, b_H2 = -0.06, b_O2 = -0.12, i_0 = 1e-1, i_0_H2 = 2e-1, i_0_O2 = 1e-3, i_pass = 1e-2, E_Flade=0.8, c_bulk_O2 = 1e-1)
# Ni_20 = Metal(label = "Ni", E_standard = -0.257, E_rev = -0.316, b = 0.12, b_H2 = -0.06, b_O2 = -0.12, i_0 = 1e-1, i_0_H2 = 2e-1, i_0_O2 = 1e-3, i_pass = 1e-2, E_Flade=1.1, c_bulk_O2 = 1e-1)


# plot_metal(Ni_0, diffusion_boundary_layer)
# plot_metal(Ni_10, diffusion_boundary_layer, linestyle='--')
# # show_plot()
# # Needs to be a different pH
# pH = 1
# E_rev_HER = 0 - (GASS_CONSTANT * temperature)/(2 * FARADAY) * 2 * pH * np.log(10)
# E_rev_ORR = 1.23 - (GASS_CONSTANT * temperature)/(4 * FARADAY) * 4 * pH * np.log(10)
# plot_metal(Ni_20, diffusion_boundary_layer, linestyle='-.')
# show_plot()



# plot_metal(Ma, diffusion_boundary_layer)
# show_plot()
# plot_metal(Mb, diffusion_boundary_layer)
# show_plot()

# There is some funny buisniss with the log plots. It shows differently if log comes from matplotlib compared to just np.log10
# Or does it?

# plot_galvanic(Ma, Mb, diffusion_boundary_layer)
# show_plot()
