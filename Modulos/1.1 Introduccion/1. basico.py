# pag 20
"""El encoding no es más que una directiva que se coloca al
inicio de un archivo Python, a fin de indicar al sistema, la
codificación de caracteres utilizada en el archivo.
"""
# -*- coding: utf-8 -*-

# Variables
variable = "valor"

# Constantes(ESTAN EN MAYUSCULA)
CONSTANTE = "valor"

# Tipos de datos
cadena = "texto"
cadenaMultilinea = """esto es una oracion
de varias lineas"""
entero = 56
octal = 113
hexadecimal = 0x23
real = 123.234
booleano = True
booleano = False

# Operadores Aritméticos
"""
+ Suma a = 10 + 5
- Resta a = 12 - 7
- Negación a = -5
* Multiplicación a = 7 * 5
** Exponente a = 2 ** 3
/ División a = 12.5 / 2
// División entera a = 12.5 // 2
% Módulo a = 27 % 4 
"""

# Tipos de datos complejos

## Las tuplas no pueden ser modificadas, ni agregar nuevos valores 
tupla = ('cadena de texto', 15, 2.8, 'otro dato', 25)  # tupla[0:] 
lista = ['cadena de texto', 15, 2.8, 'otro dato', 25]  # lista[1:3]
diccionario = {'clave_1': 1, 'clave_2': 2, 'clave_7': 7}  # diccionario['clave_2']

## forma de acceder a sus datos
print(tupla[:2])  #desde la primera posicion hasta la posicion 1
print(lista[1:])  #desde la posicion 1 hasta el final
print(lista[1:4]) #desde la posicion 1 hasta la 3


# Estructuras de Control de Flujo

## Asignación múltiple
a, b, c = 'string', 15, True

mi_tupla = ('hola mundo', 2011)
texto, anio = mi_tupla 

## Estructuras de control de flujo condicionales
compra = 1
if compra <= 100:
    print ("Pago en efectivo")
elif compra > 100 and compra < 300:
    print ("Pago con tarjeta de débito")
else:
    print ("Pago con tarjeta de crédito")


## Estructuras de control iterativas

### bucle while
anio = 2001
while anio <= 2012:
    print ("Informes del Año", str(anio))
    anio += 1

### Bucle for
mi_lista = ['Juan', 'Antonio', 'Pedro', 'Herminio']
for nombre in mi_lista:
    print (nombre)
