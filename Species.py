
from ..convert_to_SI import *


# MAYBE THEY ARE BETTER AS DICTIONARIES OR STRUCTS?
# Like this?

def create_species(G_standard): return dict(G_standard = G_standard)

species = {
    'e-' : create_species(G_standard=0),
    'H+' : create_species(G_standard=0),
    'H2' : create_species(G_standard=0)
}







class Species:
  def __init__(self,
            label = '', # Should it be called notation?
            charge = int,
            state = '', # Or maybe a bool that is disolved true false?
            G_standard = int, # kilo*joule/mole
            activity = float # Maybe this should not be in here? YES I HAVE DECIDED THAT
        ):
    self.label = label
    self.charge = charge
    self.state = state
    self.G_standard = G_standard* kilo*joule/mole

    if label == 'e' or label == 'e-': self.activity = 1
    elif charge == 0: self.activity = 1
    else: self.activity == activity


# MAYBE THEY ARE BETTER AS DICTIONARIES OR STRUCTS?




electron = Species(label='e', charge=-1, state='solid', activity=1) # Is it solid?
hydrogen_ion, proton = Species(label='H+', charge=+1, state='aq'), Species(label='H+', charge=+1, state='aq')
hydroxide = Species(label='(OH)-', charge=-1, state='aq')
hydrogen_gas = Species(label='H2', charge=0, state='gas')
water = Species(label='H2O', charge=0, state='liquid')
oxygen_gas = Species(label='O2', charge=0, state='gas')