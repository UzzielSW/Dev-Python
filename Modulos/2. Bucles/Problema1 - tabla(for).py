num = 1
tabla = input("\n digite que tabla desea ejecutar: ")
print()
for num in range(13):
	ope = num*int(tabla)
	print (str(tabla) + "x" + str(num) + "=" + str(ope))
	num+=1