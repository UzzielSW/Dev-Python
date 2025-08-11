# pag 89
# Módulos de sistema
"""
Entre los módulos de sistema que Python nos provee a través de su librería estándar,
podemos destacar tres: os, sys, y subprocess.
"""

# Módulo os
## Archivos y directorios
"""
El módulo os nos provee de varios métodos para trabajar de forma portable con las
funcionalidades del sistema operativo. 
"""

## El módulo os y las variables de entorno
"""
El módulo os también nos provee de un diccionario con las variables de 
entorno relativas al sistema. Se trata del diccionario environ:

import os
for variable, valor in os.environ.iteritems():
    print "%s: %s" % (variable, valor)
"""

## os.path
"""
El módulo os también nos provee del submódulo path (os.path) el cual nos permite
acceder a ciertas funcionalidades relacionadas con los nombres de las rutas de 
archivos y directorios
"""

 
# Módulo sys
"""
El módulo sys es el encargado de proveer variables y funcionalidades, directamente
relacionadas con el intérprete. 
"""

#Módulo subprocess
"""
El módulo subprocess es aquel que nos permite trabajar de forma directa con órdenes
del sistema operativo.

El módulo subprocess se presenta en este capítulo
solo con fines educativos, mostrando ejemplos básicos
y sencillos. Por lo tanto, se recomienda tener mucho
cuidado en el uso de este módulo, desaconsejando su
uso para órdenes que puedan comprometer el
sistema.
"""

# Módulos para el programador
## Debuguear código con Pdb
"""
El módulo pdb nos sirve para controlar paso a paso, la ejecución de nuestros programas.
Pdb se utiliza solo para debuguear y su utilidad consiste en permitirnos conocer el lugar
exacto y el por qué, nuestro script falla.
Imagina que tienes un archivo que genera errores y no logras descubrir la solución.
Puedes importar el módulo pdb y hacer una llamada a pdb.Pdb().set_trace() en la
línea, a partir de la cuál, deseas que tu script comience a “caminar paso a paso” para así,
descubrir el error:

# -*- coding: utf-8 -*-
import pdb
from subprocess import call, Popen, PIPE
# Limpiar la pantalla
call("clear")
pdb.Pdb().set_trace()
proceso = Popen(['ls', '-lha'], stdout=PIPE, stderr=PIPE)
error_encontrado = proceso.stderr.read()
proceso.stderr.close()
listado = proceso.stdout.read()
proceso.stdout.close()
if not error_encontrado:
    print listado
else:
    print "Se produjo el siguiente error:\n%s" % error_encontrado
"""


# Módulos e Internet
## Acceder al navegador Web
