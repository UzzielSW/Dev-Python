# pag 33
# Creando módulos empaquetados
"""
para que una carpeta pueda ser considerada un paquete, debe
contener un archivo de inicio llamado __init__.py. Este archivo, no necesita contener
ninguna instrucción. De hecho, puede estar completamente vacío.

 paquete
 ├── __init__.py
 ├── modulo1.py
 └── subpaquete
     ├── __init__.py
     ├── modulo1.py
     └── modulo2.py
"""

# Importando módulos enteros
"""
import modulo       # importar un módulo que no pertenece a un paquete
import paquete.modulo1      # importar un módulo que está dentro de un paquete
import paquete.subpaquete.modulo1
"""

# Alias
"""
Es posible también, abreviar los namespaces mediante un “alias”. Para ello, durante la
importación, se asigna la palabra clave as seguida del alias con el cuál nos referiremos
en el futuro a ese namespace importado:

import modulo as m
import paquete.modulo1 as pm
import paquete.subpaquete.modulo1 as psm

Luego, para acceder a cualquier elemento de los módulos importados, el namespace
utilizado será el alias indicado durante la importación:

print m.CONSTANTE_1
print pm.CONSTANTE_1
print psm.CONSTANTE_1
"""

# Importar módulos sin utilizar namespaces
"""
from paquete.modulo1 import CONSTANTE_1
from paquete.modulo1 import CONSTANTE_1, CONSTANTE_2

# para importar todo (no es recomendado para que no aya conflictos de nombres)
from paquete.modulo1 import *

# Pero ¿qué sucede si los elementos importados desde módulos diferentes tienen los
mismos nombres? En estos casos, habrá que prevenir fallos, utilizando alias para los
elementos:

from paquete.modulo1 import CONSTANTE_1 as C1, CONSTANTE_2 as C2 
print C1
print C2
"""