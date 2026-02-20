
import numpy as np

# import Species

HER = '2H+ + 2e- = H2'
ORR = 'O2 + 4H+ + 4e- = 2H2O'

def create_species(G_standard): return dict(G_standard = G_standard) # This step is unecesarry

# At 25 C
species = {
    'e-' : create_species(G_standard=0),
    'H+' : create_species(G_standard=0),
    'H2' : create_species(G_standard=0),
    'H2O' : create_species(G_standard=-237.1),
    'O2' : create_species(G_standard=0)
}

def create_reaction(reaction, E_standard):
    reaction = split_reaction(reaction)
    return dict(reactants=reaction['left_side'], products=reaction['right_side'], E_standard=E_standard)


def split_species(species):
    if species[0].isdigit() == False:
        return [1, species]
    digits = 0
    for i in range(len(species)):
        if species[i].isdigit() == True: digits = digits+1
        else: return [int(species[:digits]), species[digits:]]  # Splits the string into amount and species


# Using left_side right_side instead of reac and prod beacuase then I am open for calculating oxidation and stuff
def split_reaction(reaction):
    left_side, right_side = reaction.split(' = ', 1)
    left_side, right_side = left_side.split(' + '), right_side.split(' + ')
    reaction = {
        'left_side': [],
        'right_side': []
    }
    for s, species in enumerate(left_side):
        left_side[s] = species.replace(" ", "")
        reaction['left_side'] = reaction['left_side'] + split_species(left_side[s])
    for s, species in enumerate(right_side):
        right_side[s] = species.replace(" ", "")
        reaction['right_side'] = reaction['right_side'] + split_species(right_side[s])
    return reaction

# print(split_reaction(HER))




def G_standard(reaction):
    free_energy = 0
    for s in reaction['products']:
        free_energy = free_energy + species.get(s[0])*species.get(s[1]).get('G_standard')
    for s in reaction['reactants']:
        free_energy = free_energy - species.get(s[0])*species.get(s[1]).get('G_standard')

print('Gibbs free energy of reaction', G_standard(create_reaction(HER, 0)))








# # --- Move these into a file with constants ---
# FARADAY = 96485
# GASS_CONSTANT = 8.314
# KELVIN = 273
















# # --- This is bad, redo it ---
# pH = 8 # pH
# temp_celsius = 25 # Celsius
# exposed_area = 1 # m^2
# temperature = KELVIN + temp_celsius # Kelvin


# def log(value):
#    return np.log10(np.abs(value))



# E_rev_HER = 0 - (GASS_CONSTANT * temperature)/(2 * FARADAY) * 2 * pH * np.log(10)
# E_rev_ORR = 1.23 - (GASS_CONSTANT * temperature)/(4 * FARADAY) * 4 * pH * np.log(10)



# def reduction_potential(metal, T, z, a_prod, a_reac):
#     return metal.E_standard - (GASS_CONSTANT * T)/(z * FARADAY) * np.log(10) * np.log10(a_prod/a_reac)

# # Viser feil HER og ORR
# def i_current_density(E, b, i_0, E_rev):
#     return i_0 * 10**((E - E_rev) / b)
# def E_potential(i, b, i_0, E_rev):
#     return b * log(i / i_0) + E_rev

# def i_HER(E, metal):
#     # return metal.i_0_H2 * 10**((E - E_rev_HER) / metal.b_H2)
#     return i_current_density(E, metal.b_H2, metal.i_0_H2, E_rev_HER)
# def i_ORR(E, metal):
#     # return metal.i_0_O2 * 10**((E - E_rev_ORR) / metal.b_O2)
#     return i_current_density(E, metal.b_O2, metal.i_0_O2, E_rev_ORR)


# def i_metal_oxidation(E, metal):
#     active = lambda E: i_current_density(E, metal.b, metal.i_0, metal.E_rev)
#     passive = lambda E: metal.i_pass
#     if metal.i_pass == None or metal.E_Flade == None:
#        return active(E)
#     else:
#         return np.piecewise(E, [E <= metal.E_Flade, E > metal.E_Flade], [active, passive])

# def i_lim(E, metal, diffusion_boundary_layer = None):
#     i =-(4 * FARADAY * metal.D_O2 * metal.c_bulk_O2) / diffusion_boundary_layer
#     diffusion = lambda E: i
#     not_diffusion = lambda E: i_ORR(E, metal)

#     # E_i_ORR = E_potential(i, metal)
#     E_i_ORR = metal.b_O2 * log(i / metal.i_0_O2) + E_rev_ORR

#     # Transpassiveness

#     if diffusion_boundary_layer == None:
#        return not_diffusion(E)
#     else:
#         return np.piecewise(E, [E <= E_i_ORR, E > E_i_ORR], [diffusion, not_diffusion])

# def power_of_element(molarity):
#     return -np.log10(molarity*1e-3) # Needs to be in mol/L

# def E_pitting(pCl, a=0.4, b=0.075):
#     return a + b * pCl
