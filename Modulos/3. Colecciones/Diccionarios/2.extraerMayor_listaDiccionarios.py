"""
Dado un número M y una lista de diccionarios de la forma {"prod": "manzana", "pre":5.5}, 
devolver una lista con los M productos más caros. 2, 
[{"prod":"pan", "pre": 100}, 
{"prod":"arroz", "pre": 50}, 
{"prod":"leche", "pre": 90}, 
{"prod":"carne", "pre": 300}]->[{"prod":"pan", "pre": 100}, {"prod":"carne", "pre": 300}]
"""

def getIndice(dicc):
    mayor = 0
    indice = 0

    for i in dicc:
        if i["pre"] > mayor:
            mayor = i["pre"]
            indice = dicc.index(i)
            
    return indice

def main():

    numM = 3
    productos = [
        {"prod":"pan", "pre": 100}, 
        {"prod":"arroz", "pre": 50}, 
        {"prod":"leche", "pre": 90}, 
        {"prod":"carne", "pre": 300}]

    lisDicc = productos.copy()

    if(numM > len(lisDicc)):
        return

# lo que esta comentado lo puedes borrar
# print(lisDicc.index({"prod":"carne", "pre": 300}))
# print(lisDicc.pop(1))

    lisResult = []

    while numM != 0:
        maximo = getIndice(lisDicc)
        lisResult.append(lisDicc.pop(maximo))
        numM-=1

    print(f"{str(productos)} -> {str(lisResult)}")

main()