# hacer un programa que pida al usuario un caracter e indique si es vocal o no
vocales = ['a','e','i','o','u']

print("Verficar si es vocal o no")
caracter = input("ingrese un caracter: ").lower()


if len(caracter)>1:
    print("No es un caracter")
else:
    if caracter in vocales:
        print("SI es una vocal")
    else:
        print("NO es una vocal")