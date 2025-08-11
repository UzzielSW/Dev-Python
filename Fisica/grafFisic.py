lista = [0,1,3,12,43,102,200,304,345]

cuadros = int(input("ingrese la cantidad de cuadros: "))
valor = float(input("valor de cada cuadro: "))

cuadros *= 10

for i in range(cuadros+1):
    aux = i * valor
    redondeado = round(i * valor)
    if (int(aux) in lista) or (redondeado in lista):
        print(f"{aux:.2f} en cuadro {i}")
    else:
        continue


