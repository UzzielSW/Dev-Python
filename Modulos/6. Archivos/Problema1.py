print("\n\t.:MENU:. \n\n\t1.agregar contactos\n\t2.visualizar contactos existentes\n\t3.eliminar todos los contactos")
opc = input("\n -elija una opcion: ")
opc = int(opc)

if (opc == 1):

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

elif (opc == 2):

	print ("\n\tContactos: ")
	archivo = open("ejemplo.csv")

	print (archivo.read())


elif (opc == 3):
	archivo = open("ejemplo.csv","a")
	archivo.truncate()

	print("\n\tse han eliminado sus contactos")

	archivo.close()

else:

	print("\n\tingrese otro numero")


