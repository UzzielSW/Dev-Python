"""
Dada una cadena, devolver la cantidad de . que tiene al comienzo la cadena. ".....casa"->5.

i => iterador de la cadena
cantidad -> contador
"""

cadena = input("Ingrese la cadena: ")

def buscar(cadena):
    cantidad = 0
    
    for i in cadena:
        if(i != '.'): 
            break

        cantidad += 1

    return cantidad

print(f"\"{cadena}\" -> {str(buscar(cadena))}")