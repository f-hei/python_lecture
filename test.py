import numpy as np
'''
schmpkt_kelvin = [200, 130, -10, 20, 77, 120, 35]
stoff = ["idk1", "idk2", "falsch", "idk4", "idk5", "idk6", "idk7"]
smp_masked = [el-273 for el in schmpkt_kelvin if el > 0]
stoff_masked = [el2 for el1, el2 in zip(schmpkt_kelvin, stoff) if el1 > 0]

for idx, (stf, tmp) in enumerate(zip(smp_masked, stoff_masked)):
    idx = idx + 1 
    print(f"{idx}. Der  Schmelzpunkt von {tmp} liegt bei {stf} °C.")
'''

'''
my_list = [12, 1, 16]   # molare Massen: C, H, O # Listen = gegeben
my_string = "C6H12O6"   # Glucose

wasserstoff = int(my_string[3] + my_string[4]) * my_list[1]   # auszufüllen
sauerstoff = int(my_string[-1]) * my_list[2]                # auszufüllen
kohlenstoff = int(my_string[1]) * my_list[0]                # auszufüllen
mol_mass = sauerstoff + kohlenstoff + wasserstoff           # auszufüllen
print(f"Die molare Masse von Glucose beträgt {mol_mass} g/mol.") # Auszufüllen (gewünschte Ausgabe als Aufgabenstellung)


temperaturen = [235, 342, 600, 273] # Temperaturen in Kelvin

for i in range(len(temperaturen)):
    temperaturen[i] = temperaturen[i] - 273

print(temperaturen) 
'''

'''
temperaturen = [235, 342, -10, 600, 273] # smp in kelvin
stoffe = ["la", "la", "Helium", "la", "la"] # noch stoffe suchen und temperaturen matchen

temp_masked = [el - 273 for el in temperaturen if el > 0] # auszufüllen
stoffe_masked = [el1 for el1, el2 in zip(stoffe, temperaturen) if el2 > 0] # auszufüllen

for idx, (stf, temp) in enumerate(zip(stoffe_masked,temp_masked)):
    idx = idx + 1 
    print(f"{idx}. Der  Schmelzpunkt von {stf} liegt bei {temp} °C.")
'''


'''
Siedepkt_wasser = 100
Temperatur1 = 105

Masse_Glucose = 180
Masse_Ribose = 150


Hitze = True
Katalysator = False

Kittel = True
Schutzbrille = False

Glasgerät_dreckig = True

print("Um zu Sieden muss dem Wasser noch mehr Wärme zugeführt werden:", )

print("Glucose ist ein Isomer von Ribose:", )


print("H2O2 zersetzt sich:", Hitze or Katalysator) 

print("Studierende/r darf das Labor betreten:", Kittel and Schutzbrille)

print("Das Glasgerät kann verwendet werden:", not Glasgerät_dreckig)

'''

