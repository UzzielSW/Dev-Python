'''
Hacer un programa que simule a un cajero automatico con un saldo inicial de $1000 con el siguiente menu de opciones:

1.Ingresar dinero en la cuenta
2.Retirar dinero de la cuenta
3.Mostrar dinero disponible
4.Salir
'''

saldo = 1000

print("""
    .:Menu:.
1.Ingresar dinero en la cuenta
2.Retirar dinero de la cuenta
3.Mostrar dinero disponible
4.Salir

""")

opc = int(input("opcion? "))

while(0<opc<4):
    if opc == 1:
        valor = float(input("monto a ingresar: "))
        saldo += valor
        print(f"Saldo actual: {saldo} ")

    elif opc == 2:
        valor = float(input("monto a retirar: "))
        if  0 < valor <= saldo:
            saldo -= valor
            print(f"Saldo nuevo: {saldo} ")
        else:
            print("Saldo insuficiente")

    elif opc == 3:
        print(f"Saldo nuevo: {saldo} ")

    opc = int(input("opcion? "))
else:
    print("Opcion no valida")