###
# EXERCICIS (funcions)
###

# Exercici 1: Funció de salutació
# Crea una funció saludar_a(nom, salutacio="Hola") que imprimeixi la salutació seguida del nom.
# Prova-la amb i sense el segon argument.
def saludar_a(nom, salutacio="Hola")
    print(f"{salutacio} {nom}")
saludar_a("Jordi")
saludar_a("Jordi", "Buenas tardes")

# Exercici 2: Parell o senar
# Crea una funció es_parell(numero) que retorni True si el número és parell i False si no ho és.
def es_parell(nombre):
  return nombre%2 == 0
print(es_parell(18))
print(es_parell(19))

# Exercici 3: Mitjana d'una llista
# Crea una funció mitjana(numeros) que rebi una llista de números i en retorni la mitjana.
# Fes servir un bucle for.
def mitjana(numeros):
  suma = 0
  for numero in numeros:
    suma += numero
  return suma / len(numeros)
print(mitjana([10, 20, 35]))

# Exercici 4: Suma amb *args
# Crea una funció sumar_tot(*args) que retorni la suma de tots els números rebuts.
# Prova-la amb 2, 5 i 10 arguments.
def sumar_tot(*args):
    suma = 0
    for numer in args:
        suma+=numer
    return suma
print(sumar_tot(2, 5))
print(sumar_tot(2, 5, 7, 11, 13))
print(sumar_tot(2, 5, 7, 11, 13, 17, 19, 23, 29, 31))

# Exercici 5: Taula de multiplicar
# Crea una funció taula_multiplicar(numero, limit=10) que imprimeixi la taula de multiplicar
# del número fins al límit indicat, fent servir range().
def taula_multiplicar(numero, limit=10):
  for i in range(limit + 1):
    print(f"{numero} x {i} = {numero * i}")

taula_multiplicar(8)
taula_multiplicar(8, 7)
# Exercici 6: Informació amb **kwargs
# Crea una funció mostrar_perfil(**kwargs) que imprimeixi cada parella clau: valor.
# Crida-la amb les dades d'un estudiant (nom, edat, grau).
def mostrar_perfil(**kwargs):
  for clau, valor in kwargs.items():
    print(f"{clau}: {valor}")
mostrar_perfil(Nom="Jordi", Edat=19, Grau="Enginyeria en Telecos")
print("\n")

# Exercici 7: Reconvertir exercicis anteriors
# Torna a l'exercici del factorial (while) i del màxim d'una llista (for)
# i converteix-los en funcions que retornin el resultat.
def factorial(n):
    comptador = 1
    factor = 1
    while comptador <= n:
      factor *= comptador
      comptador += 1
    return factor

def maxim (nombres):
  max = nombres[0]
  for i in nombres:
    if max < i:
      max = i
  return max

print(f"El factorial de 5 és {factorial(5)}.") 
print(f"El valor màxim de la llista és {maxim([29, 30, 200, -5])}.")

# Exercici 8: Comptar vocals
# Crea una funció comptar_vocals(text) que rebi una cadena de text i retorni quantes vocals
# (a, e, i, o, u) conté. Ha de funcionar tant amb majúscules com amb minúscules.
def comptar_vocals(text):
  vocals = "aeiouàèéíòóúïü"
  comptador = 0
  for lletra in text.lower():
    if lletra in vocals:
      comptador += 1
  return comptador

print(f"Vocals a 'JordiBall': {comptar_vocals('JordiBall')}")  # 3
print(f"Vocals a 'Barça': {comptar_vocals('Barça')}")

# Exercici 9: Retorn múltiple (mínim i màxim)
# Crea una funció minim_i_maxim(numeros) que rebi una llista de números i retorni tant el valor
# mínim com el valor màxim alhora. Desempaqueta el resultat en dues variables.
def minim_i_maxim(numeros):
  min = numeros[0]
  max = numeros[0]
  for i in numeros:
    if min > i:
      min = i
    if max < i:
      max = i
  print(f"Valor mínim: {min}\nValor màxim: {max}")
minim_i_maxim([20, -500, 15, 1000])
        
# Exercici 10: Palíndrom
# Crea una funció es_palindrom(text) que retorni True si una paraula es llegeix igual d'esquerra a dreta
# que de dreta a esquerra (ignorant majúscules i minúscules), i False en cas contrari.
def es_palindrom(text):
  text_net = text.lower()
  return text_net == text_net[::-1]
print(es_palindrom("Alomomola"))
print(es_palindrom("Sano"))