
import numpy as np
import matplotlib.pyplot as plt

from functions import reduction_potential

pH_range = [0,14]
E_range = [-3,1] # Volt

# Gibbs
# G = G_standard - R*T* np.log(10) * np.log10(Q)      # equilibrium gives G = 0 solve for pH

# Nernst
# E_rev = E_standard - (R*T)/(z*F) * np.log(10) * np.log10(Q)    # solve for E_rev

def draw_linear_line(x,y):
    plt.plot(x,y)