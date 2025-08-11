def menu():

	print("\n\t.:MENU:. \n\n\t1.agregar contactos\n\t2.visualizar contactos existentes\n\t3.eliminar todos los contactos")
	
def agregar():

	print ("\n\tregistro de contactos: ")
	archivo = open("ejemplo.csv","a")

	nombre = input("\n digite su nombre: ")
	apellido = input(" digite su apellido: ")
	email = input(" digite su email: ")
	print("\n\tse guardo sus datos")

	archivo.write("\n")
	archivo.write("\nnombre: "+nombre)
	archivo.write("\napellido: "+apellido)
	archivo.write("\nemail: "+email)

	archivo.close()

def mostrar():

	print ("\n\tContactos: ")
	archivo = open("ejemplo.csv")

	print (archivo.read())

def eliminar():

	archivo = open("ejemplo.csv","a")
	archivo.truncate()

	print("\n\tse han eliminado sus contactos")

	archivo.close()

menu()

opc = input("\n -elija una opcion: ")
opc = int(opc)

if (opc==1):
	agregar()

elif (opc==2):
	mostrar()

elif (opc==3):	
	eliminar()

else:
	print("\n\tingrese otro numero")

