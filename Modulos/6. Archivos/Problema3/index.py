"""
	leer un archivo con contenido de usuario:
	"name ID age"
	¨¨
	¨¨
	¨¨

	luego convertirlo a lista por linea
	["name ID age", "name ID age", "name ID age"]

	luego cada elemento de la lista convertirlo a lista, osea se convertiria a una matriz.

	asi obtener cada elemento por individual y luego imprimirlo

	[["name","ID", "age"],["name","ID", "age"],["name","ID", "age"]]
"""
try:
	with open("test.txt") as File:
		text1=File.read()
		text2=text1.split("\n")
		text3= [i.split(" ") for i in text2]
		for i in text3:
			print("name: %s | ID: %s | age: %s"%(i[0],i[1],i[2]))

except:
	print("\n error")
else:
	pass
finally:
	pass