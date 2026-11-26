# Exercici 10: Període d'un senyal
# Donades les freqüències següents, en hertzs:
# frequencies = [50, 100, 500, 1000]
# Fent servir un bucle for, calcula el període de cada senyal amb la fórmula
# T = 1 / f i imprimeix cada freqüència amb el seu període en segons.
frequencies = [50, 100, 500, 1000]
comptador = 0
print("Període de les fequències:")
for num in frequencies:
  print(f"T{comptador} = {1/num:.3f} segons")
  comptador += 1