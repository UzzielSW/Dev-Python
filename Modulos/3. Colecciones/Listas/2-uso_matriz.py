# -*- coding: utf-8 -*-

# establecer la dimension de la matriz
filas = 3
colum = 3
matriz = []
for i in range(filas):
	matriz.append([0]*colum)
print (matriz)


#rellenar la matriz
contador = 1
for i in range(filas):
	for j in range(colum):
		#contador = input()
		#contador = int(contador)
		matriz[i][j] = contador
		contador+=1
print(matriz)


#imprimir la matriz

for i in matriz:
	for j in i:
		print (j,end = ' ')
	print()
