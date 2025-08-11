# leer archivo
archivo = open("texto.txt")
print(archivo.read())

# escribir en archivo
archivo=open("texto.txt","a")
pedir = input("\n escribir en el archivo: ")
archivo.write("\n" + pedir)