"""
Escriba una programa donde cree una lista con los siguientes personajes del señor de los anillos:

personaje 1: 

Nombre: Aragom
Clase: guerrero
Raza: Dunadan del Norte

personaje 2: 

Nombre: Gandalf
Clase: Mago
Raza: Istar

personaje 3: 

Nombre: Legolas
Clase: Arquero
Raza: Arquero Sindar
"""

Personajes = []

pj1 = {"Nombre" : "Aragom", "Clase" : "guerrero", "Raza" : "Dunadan del Norte"}
pj2 = {"Nombre" : "Gandalf", "Clase" : "Mago", "Raza" : "Istar"}
pj3 = {"Nombre" : "Legolas", "Clase" : "Arquero", "Raza" : "Arquero Sindar"}

Personajes.append(pj1)
Personajes.append(pj2)
Personajes.append(pj3)

for pj in Personajes:
	print("\n Personaje: ")
	for clave, value in pj.items():
		print(f" {clave}: {value} ")