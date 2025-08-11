"""
Dado un conjunto de números, y un número aparte, devolver cuál es el número 
del conjunto más cercano al dado. {4,6,12,15,22}, 9->6 (podría haber devuelto 
12 también)

diferencia -> variable para almacenar la cercania entre cada elemento
                de la lista y el numero aparte
"""

numeros = [4,6,12,15,22]
diferencia = {}

numero = 9 # numero aparte

for i in numeros:
    if i < numero:
        diferencia[i] = numero - i
    else:
        diferencia[i] = i - numero

long_mas_cercana = min(diferencia.values())
valores_filtrados = dict(filter(lambda x: x[1] == long_mas_cercana, diferencia.items()))
resultados = list(valores_filtrados.keys())

# si quiere que solo imprima un numero. poner: resultados[0]
print(f"{numero} -> {str(resultados)}")