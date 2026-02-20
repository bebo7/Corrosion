
from .Reaction import Reaction
from .Species import *

# Example from you:
# reaction_1 = Reaction([Ac3, 3*e], [Ac], -2.20)

# I will assume you represent species as strings:
# "Ac3+", "e-", "Ag+", etc.
# and stoichiometric multiples as separate entries, e.g. ["Ag+", "Ag+", ...]
# If instead your class supports algebraic multiplication (3*e), then replace accordingly.



# Actinium
reaction_1  = Reaction(["Ac3+", 3*electron], ["Ac"], -2.20)



Ag = Species(label='Ag', charge=0, state='solid', activity=1)
# Ag+ = Species(label='Ag+', charge=0, state='solid', activity=1)
# Ag2+ = Species(label='Ag2+', charge=0, state='solid', activity=1)
# Ag(ac) = Species(label='Ag(ac)', charge=0, state='solid', activity=1)
# (ac) = Species(label='(ac)-', charge=0, state='solid', activity=1)
AgBr = Species(label='Ag', charge=0, state='solid', activity=1)
# Br- = Species(label='Br-', charge=0, state='aq', activity=1)
Ag = Species(label='Ag', charge=0, state='solid', activity=1)
Ag = Species(label='Ag', charge=0, state='solid', activity=1)
Ag = Species(label='Ag', charge=0, state='solid', activity=1)
Ag = Species(label='Ag', charge=0, state='solid', activity=1)
Ag = Species(label='Ag', charge=0, state='solid', activity=1)
Ag = Species(label='Ag', charge=0, state='solid', activity=1)
Ag = Species(label='Ag', charge=0, state='solid', activity=1)
Ag = Species(label='Ag', charge=0, state='solid', activity=1)

# Silver
reaction_2  = Reaction(["Ag+" , electron], [Ag], 0.7996)
reaction_3  = Reaction(["Ag2+", electron], ["Ag+"], 1.980)
reaction_4  = Reaction(["Ag(ac)", electron], ["Ag+(ac)-"], 0.643)
reaction_5  = Reaction([AgBr, electron], ["Ag+", "Br-"], 0.37133)
#Fortsett herifra med dobbeltsjekking
reaction_6  = Reaction(["Ag2CO3", 2*electron], ["Ag+", "CO3^2-"], 0.4677)
reaction_7  = Reaction(["AgCl", electron], ["Ag", "Cl-"], 0.22233)
reaction_8  = Reaction(["AgCN", electron], ["Ag", "CN-"], -0.197)
reaction_9  = Reaction(["Ag2CO3", 2*electron], ["Ag", "CO3^2-"], -0.47)
reaction_10 = Reaction(["Ag2CrO4", 2*electron], ["Ag", "CrO4^2-"], 0.446)
reaction_11 = Reaction(["AgF", electron], ["Ag", "F-"], 0.799)
reaction_12 = Reaction(["Ag3[Fe(CN)6]+", "4*e-"], ["Ag+", "[Fe(CN)6]4-"], 0.178)
reaction_13 = Reaction(["AgI", electron], ["Ag", "I-"], -0.15224)
reaction_14 = Reaction(["AgIO3", electron], ["Ag", "IO3-"], 0.36)
reaction_15 = Reaction(["Ag2MoO4", 2*electron], ["Ag", "MoO4^2-"], 0.4573)
reaction_16 = Reaction(["AgNO2", electron], ["Ag", "NO2-"], -0.37)
reaction_17 = Reaction(["Ag2O2", 2*electron], ["Ag", "O2-"], 0.759)
reaction_18 = Reaction(["Ag2O", "H2O", 2*electron], ["Ag", "2*OH-"], 0.739)
reaction_19 = Reaction(["Ag3+", electron], ["Ag+"], 1.98)
reaction_20 = Reaction(["AgO-", 2*electron], ["Ag+"], 0.342)
reaction_21 = Reaction(["AgO", "H+", 2*electron], ["Ag", "H2O"], 1.802)
reaction_22 = Reaction(["Ag2O", "H2O", 2*electron], ["Ag", "2*OH-"], 0.604)
reaction_23 = Reaction(["AgOCN", electron], ["Ag", "OCN-"], 0.4071)
reaction_24 = Reaction(["Ag2S", 2*electron], ["Ag", "S2-"], 0.69)
reaction_25 = Reaction(["Ag2S", "2*H+", 2*electron], ["Ag", "H2S"], -0.0366)
reaction_26 = Reaction(["AgSCN", electron], ["Ag", "SCN-"], 0.08591)
reaction_27 = Reaction(["Ag2SeO3", 2*electron], ["Ag", "SeO3^2-"], 0.89)
reaction_28 = Reaction(["Ag2SO3", 2*electron], ["Ag", "SO3^2-"], 0.64)
reaction_29 = Reaction(["Ag2WO4", 2*electron], ["Ag", "WO4^2-"], -0.46)


# Aluminium
reaction_30 = Reaction(["Al3+", "3*e-"], ["Al"], -1.662)
reaction_31 = Reaction(["Al(OH)3", "3*e-"], ["Al", "3*OH-"], -2.31)
