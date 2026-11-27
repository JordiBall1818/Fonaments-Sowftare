# Exercici 10: Palíndrom
# Crea una funció es_palindrom(text) que retorni True si una paraula es llegeix igual d'esquerra a dreta
# que de dreta a esquerra (ignorant majúscules i minúscules), i False en cas contrari.

def es_palindrom(text):
  text_net = text.lower()
  return text_net == text_net[::-1]
print(es_palindrom("Alomomola"))
print(es_palindrom("Sano"))