# Exercici 6: Comptar paraules
# Donada la llista de paraules:
# paraules = ["sol", "lluna", "sol", "estrella", "lluna", "sol"]
# Crea un diccionari que indiqui quantes vegades apareix cada paraula.
paraules = ["sol", "lluna", "sol", "estrella", "lluna", "sol"]
comptador = {}
for clau in paraules:
  if clau in comptador:
    comptador[clau] += 1
  else:
    comptador[clau] = 1
print(comptador)