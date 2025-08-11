# pag 71
# Métodos de agregado

## Agregar un elemento al final de la lista
"""
Método: append(“nuevo elemento”)
>>> nombres_masculinos = ["Alvaro", "Jacinto", "Miguel", "Edgardo", "David"]
>>> nombres_masculinos.append("Jose")
>>> print nombres_masculinos
['Alvaro', 'David', 'Edgardo', 'Jacinto', 'Jose', 'Ricky', 'Jose']
"""
## Agregar varios elementos al final de la lista
"""
Método: extend(otra_lista)
>>> nombres_masculinos.extend(["Jose", "Gerardo"])
>>> print nombres_masculinos
['Alvaro', 'David', 'Edgardo', 'Jacinto', 'Jose', 'Ricky', 'Jose', 'Jose', 'Gerardo']
"""
## Agregar un elemento en una posición determinada
"""
Método: insert(posición, “nuevo elemento”)
>>> nombres_masculinos.insert(0, "Ricky")
>>> print nombres_masculinos
['Ricky', 'Alvaro', 'David', 'Edgardo', 'Jacinto', 'Jose', 'Ricky', 'Jose', 'Jose', 'Gerardo'] 
"""

# Métodos de eliminación

## Eliminar el último elemento de la lista
"""
Método: pop()
Retorna: el elemento eliminado
>>> nombres_masculinos.pop()
'Gerardo'
>>> print nombres_masculinos
['Ricky', 'Alvaro', 'David', 'Edgardo', 'Jacinto', 'Jose', 'Ricky', 'Jose', 'Jose']
"""
## Eliminar un elemento por su índice
"""
Método: pop(índice)
Retorna: el elemento eliminado
>>> nombres_masculinos.pop(3)
'Edgardo'
>>> print nombres_masculinos
['Ricky', 'Alvaro', 'David', 'Jacinto', 'Jose', 'Ricky', 'Jose', 'Jose']
"""
## Eliminar un elemento por su valor
"""
Método: remove(“valor”)
>>> nombres_masculinos.remove("Jose")
>>> print nombres_masculinos
['Ricky', 'Alvaro', 'David', 'Jacinto', 'Ricky', 'Jose', 'Jose'] 
"""

# Métodos de orden

## Ordenar una lista en reversa (invertir orden)
"""
Método: reverse()
>>> nombres_masculinos.reverse()
>>> print nombres_masculinos
['Jose', 'Jose', 'Ricky', 'Jacinto', 'David', 'Alvaro', 'Ricky']
"""
## Ordenar una lista en forma ascendente
"""
Método: sort()
>>> nombres_masculinos.sort()
>>> print nombres_masculinos
['Alvaro', 'David', 'Jacinto', 'Jose', 'Jose', 'Ricky', 'Ricky']
"""
## Ordenar una lista en forma descendente
"""
Método: sort(reverse=True)
>>> nombres_masculinos.sort(reverse=True)
>>> print nombres_masculinos
['Ricky', 'Ricky', 'Jose', 'Jose', 'Jacinto', 'David', 'Alvaro'] 
"""

# Métodos de búsqueda

## Contar cantidad de apariciones elementos
"""
Método: count(elemento)
>>> nombres_masculinos = ["Alvaro", "Miguel", "Edgardo", "David", "Miguel"]
>>> nombres_masculinos.count("Miguel")
2
"""
## Obtener número de índice
"""
Método: index(elemento[, indice_inicio, indice_fin])
>>> nombres_masculinos.index("Miguel")
1
>>> nombres_masculinos.index("Miguel", 2, 5)
4 
"""

# Anexo sobre listas y tuplas

## Conversión de tipos
"""
En el conjunto de las funciones integradas de Python, podemos encontrar dos funciones
que nos permiten convertir listas en tuplas y viceversa.
Estas funciones pueden ser muy útiles cuando por ejemplo, una variable declarada como
tupla, necesita ser modificada en tiempo de ejecución, para lo cual, debe convertirse en
una lista puesto que las tuplas, son inmutables. Lo mismo sucede en el caso contrario:
una variable que haya sido declarada como lista y sea necesario convertirla en una
colección inmutable.

>>> tupla = (1, 2, 3, 4)
>>> tupla
(1, 2, 3, 4)
>>> list(tupla)
[1, 2, 3, 4]
>>> lista = [1, 2, 3, 4]
>>> lista
[1, 2, 3, 4]
>>> tuple(lista)
(1, 2, 3, 4)
"""

## Concatenación simple de colecciones
"""
A diferencia de otros lenguajes, en Python es muy simple unir varias colecciones de un
mismo tipo. Simplemente, se requiere utilizar el operador suma (+) para lograrlo:

>>> lista1 = [1, 2, 3, 4]
>>> lista2 = [3, 4, 5, 6, 7, 8]
>>> lista3 = lista1 + lista2
>>> lista3
[1, 2, 3, 4, 3, 4, 5, 6, 7, 8]
>>> tupla1 = (1, 2, 3, 4, 5)
>>> tupla2 = (4, 6, 8, 10)
>>> tupla3 = (3, 5, 7, 9)
>>> tupla4 = tupla1 + tupla2 + tupla3
>>> tupla4
(1, 2, 3, 4, 5, 4, 6, 8, 10, 3, 5, 7, 9)
"""

## Valor máximo y mínimo
"""
Podemos obtener además, el valor máximo y mínimo tanto de listas como de tuplas:

>>> max(tupla4)
10
>>> max(tupla1)
5
>>> min(tupla1)
1
>>> max(lista3)
8
>>> min(lista1)
1
"""

## Contar elementos
"""
Al igual que para contar caracteres en una string, disponemos de la función integrada
len() para conocer la cantidad de elementos en una lista o en una tupla:

>>> len(lista3)
10
>>> len(lista1)
4
>>> len(tupla2)
4 
"""