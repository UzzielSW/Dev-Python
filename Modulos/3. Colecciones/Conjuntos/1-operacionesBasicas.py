# restricciones de los conjuntos
# - no permite valores duplicados.
# - no se permite insertar otra coleccion

# Inicializando un conjunto vacio
conjto = set()
# Se inicializan los conjuntos primero con la funcion set() por que sino se tomara como un diccionario.

# Conjunto Inmutable
conjtoInmutable = frozenset({1,2,3,4})

# Inicializando un conjunto con valores 
conjunto = {1,2,3,4}


# Metodos

# insertar
conjunto.add('a')

# eliminar
conjunto.discard(1)

print(conjunto)

# OPERACIONES CON CONJUNTOS

conjA = {1,2,3,8,12}
conjB = {1,2,3,4,5,6}
conjC = conjA | conjB

print("\nUnion: ", (conjA | conjB))
print("\nInterseccion: ", (conjA & conjB))
print("\nDiferencia Simetrica:  ", (conjA ^ conjB))
print("\nA: ", (conjA - conjB))
print("\nB: ", (conjB - conjA))
print("\n A es subconjunto de C: ", conjA.issubset(conjC))
print("\n B es subconjunto de C: ", conjB.issubset(conjC))
print("\n A es disconexo de B: ", conjA.isdisjoint(conjB))