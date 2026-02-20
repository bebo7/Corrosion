
from ..convert_to_SI import *
from .Species import electron, proton, water, hydrogen_gas, oxygen_gas

# MAYBE THEY ARE BETTER AS DICTIONARIES OR STRUCTS?

# Reactions are used in a new class called soultion or environment that then holds concentration/activity

class Reaction:
  def __init__(self,
            reactants = [], # Maybe it should be a string?
            products = [], # Maybe it should be a string?
            E_standard = float,      # V
            # ref = 'ref',
            # E_rev = None,           # V
            # b = None,               # V/decade
            # b_H2 = None,               # V/decade
            # b_O2 = None,               # V/decade
            # i_0 = None,             # A/m^2
            # i_0_H2 = None,          # A/m^2
            # i_0_O2 = None,          # A/m^2
            # E_Flade = None,         # V
            # i_pass = None,          # A/m^2
            # c_bulk = None,          # mol/m^3
            # c_bulk_O2 = None,          # mol/m^3
            # c_bulk_Cl = None,          # mol/m^3
            # D_O2 = 2.4e-9,               # m^2/s
            # z = None,
            reaction = '',
            label = ''
        ):
    self.reactants = reactants
    self.products = products
    self.E_standard = E_standard
    if reaction == '': self.reaction = '+'.join(reactants) + '=' + '+'.join(products)
    else: self.reaction = reaction
    self.label = label
    # self.ref = ref
    # self.b = b
    # self.b_H2 = b_H2
    # self.b_O2 = b_O2
    # self.i_0 = i_0
    # self.i_0_H2 = i_0_H2
    # self.i_0_O2 = i_0_O2
    # self.E_Flade = E_Flade # To HER
    # self.i_pass = i_pass
    # self.c_bulk = c_bulk
    # self.c_bulk_O2 = c_bulk_O2
    # self.c_bulk_Cl = c_bulk_Cl
    # self.D_O2 = D_O2
    # self.z = z


HER = Reaction(reactants=[2*proton, 2*electron], products=[hydrogen_gas], E_standard= 0*volt, label='HER')
ORR = Reaction(reactants=[oxygen_gas, 4*proton, 4*electron], products=[2*water], E_standard=1.229*volt, label='ORR')