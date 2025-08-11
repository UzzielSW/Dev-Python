"""
Escriba un programa que tenga dos listas, cree las siguientes listas(en las que no debe haber repeticiones)

- Lista de palabras que aparecen en las dos listas.
- lista de palabras que aparecen en la primera lista, pero no en la segunda. 
- lista de palabras que aparecen en la segunda lista, pero no en la primera.
- lista de palabras que aparecen en ambas listas.
"""

colec_1 = {'a','b','c','n','k'}
colec_2 = {'m','w','d','e','b'}

Union = list(colec_1 | colec_2)
colecA = list(colec_1 - colec_2)
colecB = list(colec_2 - colec_1)
interseccion = list(colec_1 & colec_2)

print(f"\n UNION: {Union}")
print(f" A: {colecA}")
print(f" B: {colecB}")
print(f" Interseccion: {interseccion}")