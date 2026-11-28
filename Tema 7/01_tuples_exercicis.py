# 📝 Exercicis sobre tuples

# 1️⃣ Crea una tupla amb els noms de 5 ciutats i mostra la segona i la penúltima ciutat.
ciutats = ("Barcelona", "Madrid", "Valencia", "Tokyo", "Kyoto")
print("Segona ciutat:", ciutats[1])
print("Penúltima ciutat", ciutats[-2])
# 2️⃣ Donada una tupla amb números enters, compta quantes vegades apareix el número 3 a la tupla.
enters = (0,1,2,3,3,3,3,4,3,6,3,18)
comptador = enters.count(3)
print(f"Hi ha {comptador} nombres 3.")
# 3️⃣ Crea una funció que rebi una tupla amb números i retorni una tupla nova amb els números ordenats de menor a major.
llista_tupla = (0, 7, 18, 12, 26, 15, -7, 8.5, 2.1)
llista = list(llista_tupla)
llista_ordenada = sorted(llista)
tupla_ordenada = tuple(llista_ordenada)
print("LLista ordenada de menor a mayor: ", tupla_ordenada)
