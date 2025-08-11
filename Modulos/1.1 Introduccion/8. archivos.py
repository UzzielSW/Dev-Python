# pag 83
# Modos de Apertura
"""
Entre los modos de apertura posibles, podemos encontrar los siguientes:

Indicador       Modo de apertura                        Ubicación del puntero
r               Solo lectura                            Al inicio del archivo
rb              Solo lectura en modo binario            Al inicio del archivo
r+              Lectura y escritura                     Al inicio del archivo
rb+             Lectura y escritura en modo binario     Al inicio del archivo
w               Solo escritura.                         Al inicio del archivo
                Sobreescribe el archivo si existe.
                Crea el archivo si no existe.
wb              Solo escritura en modo binario.         Al inicio del archivo
                Sobreescribe el archivo si existe.
                Crea el archivo si no existe.
w+              Escritura y lectura.                    Al inicio del archivo
                Sobreescribe el archivo si existe.
                Crea el archivo si no existe.
wb+             Escritura y lectura en modo binario.    Al inicio del archivo
                Sobreescribe el archivo si existe.
                Crea el archivo si no existe.
a               Añadido (agregar contenido).            Si el archivo existe, al final de éste.
                Crea el archivo si éste no existe.      Si el archivo no existe, al comienzo.
ab              Añadido en modo binario.                Si el archivo existe, al final de éste
                Crea el archivo si éste no existe.      Si el archivo no existe, al comienzo.
a+              Añadido (agregar contenido) y lectura.  Si el archivo existe, al final de éste.
                Crea el archivo si éste no existe.      Si el archivo no existe, al comienzo.
ab+             Añadido y lectura en modo binario.      Si el archivo existe, al final de éste.
                Crea el archivo si éste no existe.      Si el archivo no existe, al comienzo.
"""

# Métodos del Objeto File

"""
metodo: seek(byte) 
Mueve el puntero hacia el byte indicado

archivo = open("remeras.txt", "r")
contenido = archivo.read()
# el puntero queda
# al final del documento
archivo.seek(0)
"""

"""
metodo: read([bytes])
Lee todo el contenido de un archivo. Si se le pasa la longitud de bytes, 
leerá solo el contenido hasta la longitud indicada.

archivo = open("remeras.txt", "r")
contenido = archivo.read()
print (contenido)
"""

"""
metodo: readline([bytes]) 
Lee una línea del archivo.

archivo = open("remeras.txt", "r")
linea1 = archivo.readline()
print (linea1)
"""

"""
metodo: readlines() 
Lee todas las líneas de un archivo

archivo = open("remeras.txt", "r")
for linea in archivo.readlines():
    print (linea)
"""

"""
metodo: tell() 
Retorna la posición actual del puntero

archivo = open("remeras.txt", "r")
linea1 = archivo.readline()
mas = archivo.read(archivo.tell() * 2)
if archivo.tell() > 50:
    archivo.seek(50)
"""

"""
metodo: write(cadena) 
Escribe cadena dentro del archivo

archivo = open("remeras.txt", "r+")
contenido = archivo.read()
final_de_archivo = archivo.tell()
archivo.write('Nueva linea')
archivo.seek(final_de_archivo)
nuevo_contenido = archivo.read()
print (nuevo_contenido)
# Nueva linea
"""

"""
metodo: writelines(secuencia)
Secuencia será cualquier iterable cuyos elementos serán escritos uno por línea

archivo = open("remeras.txt", "r+")
contenido = archivo.read()
final_de_archivo = archivo.tell()
lista = ['Línea 1\n', 'Línea 2']
archivo.writelines(lista)
archivo.seek(final_de_archivo)
print (archivo.readline())
# Línea 1
print (archivo.readline())
# Línea 2
"""

"""
metodo: close() 
Cierra un archivo 

archivo = open("remeras.txt", "r")
contenido = archivo.read()
archivo.close()
print (contenido)
"""


# Propiedades del objeto file
"""
Se pueden acceder a las siguientes propiedades del objeto file:
• closed: retorna verdadero si el archivo se ha cerrado. De lo contrario, falso.
• mode: retorna el modo de apertura.
• name: retorna el nombre del archivo
• encoding: retorna la codificación de caracteres de un archivo de texto


>>> archivo = open("remeras.txt", "r+")
>>> contenido = archivo.read()
>>> nombre = archivo.name
>>> modo = archivo.mode
>>> encoding = archivo.encoding
>>> archivo.close()
>>> if archivo.closed:
...     print ("El archivo se ha cerrado correctamente")
... else:
...     print ("El archivo permanece abierto")
...
El archivo se ha cerrado correctamente
>>> nombre
'remeras.txt'
>>> modo
'r+'
>>> encoding
None
"""


# Cerrando archivos de forma automática
"""
Para que se cierren de forma automática sin necesidad de invocar al método
close(). Se trata de un bloque with:

with open("remeras.txt", "r") as archivo:
contenido = archivo.read()
print (archivo.closed)
# True
"""