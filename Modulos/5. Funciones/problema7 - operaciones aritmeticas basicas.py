'''
hacer un programa que simule el funcionamiento de una calculadora que puede realizar las 4 operaciones basicas(suma,resta,multiplicacion,division). el usuario debe especificar la operacion con el primer caracter del nombre de la operacion

suma -> S,s
resta -> R,r
multiplicacion -> M,m
division -> D,d
'''

num1 = float(input("numero 1: "))
num2 = float(input("numero 2: "))

operacion = input("operacion: ").upper()

if operacion == "S":
    print(f"Suma es: {num1+num2} ")

elif operacion == "R":
    print(f"Resta es: {num1-num2} ")

elif operacion == "M":
    print(f"Multiplicacion es: {num1*num2} ")

elif operacion == "D" or operacion == "P":
    try:
        print(f"Division es: {(num1/num2):.2f} ")
    except ZeroDivisionError:
        print("No se puede dividir entre cero")

else:
    print("Operacion no valida")