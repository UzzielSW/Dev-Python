"""
Dada una cadena, devolver la cantidad de dígitos que hay en la cadena. 
"Acá tenemos 2 dígitos" -> 1
"""
cadena = "Acá tenemos 2 dígitos"
contador = 0

for i in cadena:
    if i.isdigit():
        contador += 1
    
print(f"{cadena} -> {contador}")