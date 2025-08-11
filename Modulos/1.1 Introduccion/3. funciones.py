# pag 37
# Definiendo funciones
def funcion():
    print ("Hola Mundo")
funcion()  # llamado

## funciones con parametros
def mi_funcion(nombre, apellido):
    nombre_completo = nombre, apellido
    print (nombre_completo)

"""
Al asignar parámetros por omisión, no debe dejarse espacios en blanco ni antes ni 
después del signo =
"""
def saludar(nombre, mensaje='Hola'):
    print (mensaje, nombre)


## Parámetros arbitrarios
"""
Al igual que en otros lenguajes de alto nivel, es posible que una función, espere 
recibir un número arbitrario -desconocido- de argumentos. Estos argumentos, llegarán
a la función en forma de tupla.
"""
def recorrer_parametros_arbitrarios(parametro_fijo, *arbitrarios):
    print (parametro_fijo)
    # Los parámetros arbitrarios se corren como tuplas
    for argumento in arbitrarios:
        print (argumento)

recorrer_parametros_arbitrarios('Fixed', 'arbitrario 1', 'arbitrario 2', 'arbitrario 3')

"""
Es posible también, obtener parámetros arbitrarios como pares de clave=valor. En estos
casos, al nombre del parámetro deben precederlo dos astericos (**):
"""
def recorrer_parametros_arbitrariosClaves(parametro_fijo,**kwords):
    print (parametro_fijo)
    # Los argumentos arbitrarios tipo clave, se recorren como los diccionarios
    for clave in kwords:
        print ("El valor de", clave, "es", kwords[clave])

recorrer_parametros_arbitrariosClaves("Fixed", clave1="valor uno", clave2="valor dos")


## Desempaquetado de parámetros

def calcular(importe, descuento):
    return importe - (importe * descuento / 100)

datos = [1500, 10]
print (calcular(*datos))

def calcular2(importe, descuento):
    return importe - (importe * descuento / 100)

datos = {"descuento": 10, "importe": 1500}
print (calcular2(**datos))


# Llamadas de retorno

def funcion2():
    return "Hola Mundo"
def saludar2(nombre, mensaje='Hola'):
    print (mensaje, nombre)
    print (funcion2())

"""
es posible que se desee realizar dicha llamada, de manera dinámica, es
decir, desconociendo el nombre de la función a la que se deseará llamar. A este tipo de
acciones, se las denomina llamadas de retorno

Para conseguir llamar a una función de manera dinámica, Python dispone de dos
funciones nativas: locals() y globals()
"""
def llamada_de_retorno(func=""):
    """Llamada de retorno a nivel global"""
    return globals()[func]()

print (llamada_de_retorno("funcion"))

## Llamada de retorno a nivel local

nombre_de_la_funcion = "funcion"
print (locals()[nombre_de_la_funcion]())

"""
Si se tienen que pasar argumentos en una llamada retorno, se lo puede hacer
normalmente:
"""
def funcion3(nombre):
    return ("Hola " + nombre)

def llamada_de_retorno2(func=""):
    """Llamada de retorno a nivel global"""
    return globals()[func]("Laura")

print (llamada_de_retorno2("funcion3"))

## Llamada de retorno a nivel local

nombre_de_la_funcion = "funcion3"
print (locals()[nombre_de_la_funcion]("Facundo"))


## Saber si una función existe y puede ser llamada
"""
Durante una llamada de retorno, el nombre de la función, puede no ser el indicado.
Entonces, siempre que se deba realizar una llamada de retorno, es necesario comprobar
que ésta exista y pueda ser llamada.
"""
if nombre_de_la_funcion in locals():
    if callable(locals()[nombre_de_la_funcion]):
        print (locals()[nombre_de_la_funcion]("Emilse"))
else:
    print ("Función no encontrada")

"""
def llamada_de_retorno(func=""):
    if func in globals():
        if callable(globals()[func]):
            return globals()[func]("Laura")
    else:
        return "Función no encontrada"
print llamada_de_retorno("funcion")


El operador in, nos permitirá conocer si un elemento se encuentra dentro de una
colección, mientras que la función callable() nos dejará saber si esa función puede
ser llamada.
"""

# Llamadas recursivas

def jugar(intento=1):
    respuesta = input("¿De qué color es una naranja? ")
    if respuesta != "naranja":
        if intento < 3:
            print ("\nFallaste! Inténtalo de nuevo")
            intento += 1
            jugar(intento) # Llamada recursiva
        else:
            print ("\nPerdiste!")
    else:
        print ("\nGanaste!")
jugar()