"""
Dadas una cadena C1, y una cadena C2, devolver la posición de la SEGUNDA vez que 
aparece C2 dentro de C1. Si no aparece o lo hace una sola vez, devolver None. 
"Esto es una estatua", "st"->13
"""

C1 = "Esto es una estatua"
C2 = "st"

primeraBusqueda = C1.find(C2)
segundaBusqueda = C1.find(C2, primeraBusqueda + 1)

resp = segundaBusqueda if segundaBusqueda != -1 else None

print(f"{C2} -> {resp}")