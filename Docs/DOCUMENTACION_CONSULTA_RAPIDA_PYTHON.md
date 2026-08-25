# Guia Unificada de Python - Consulta Rapida y Secuencial

## 1. Fundamentos del lenguaje

### Variables y constantes
```python
variable = "valor"
CONSTANTE = "valor_fijo"
```

### Tipos de datos basicos
```python
cadena = "texto"
cadena_multilinea = """linea 1
linea 2"""
entero = 56
octal = 0o161
hexadecimal = 0x23
real = 123.234
booleano = True
```

### Colecciones basicas
```python
tupla = ("texto", 15, 2.8)
lista = ["texto", 15, 2.8]
diccionario = {"clave_1": 1, "clave_2": 2}

print(tupla[:2])
print(lista[1:])
print(diccionario["clave_2"])
```

### Control de flujo
```python
def tipo_pago(compra: float) -> str:
    if compra <= 100:
        return "Pago en efectivo"
    if compra < 300:
        return "Pago con tarjeta de debito"
    return "Pago con tarjeta de credito"


for anio in range(2001, 2013):
    print(f"Informes del anio {anio}")
```

### Idea clave
- Encapsula reglas de negocio en funciones.
- Usa condicionales con retornos claros.
- Usa range para bucles numericos.

## 2. Salida de datos y formato de texto

```python
nombre = "Brayan"
edad = 16
altura = 1.77

print(f"Hola {nombre}, tienes {edad} anios y mides {altura:.2f} metros")
print("Hola {} tienes {} anios y mides {:.2f} metros".format(nombre, edad, altura))
```

- Prioriza f-strings por claridad y mantenimiento.

## 3. Funciones (nivel practico)

### Funciones basicas
```python
def nombre_completo(nombre: str, apellido: str) -> str:
    return f"{nombre} {apellido}"
```

### Parametros normales y por defecto
```python
def saludar(nombre: str, mensaje: str = "Hola") -> str:
    return f"{mensaje} {nombre}"
```

### Parametros arbitrarios
```python
def recorrer_parametros_arbitrarios(parametro_fijo: str, *arbitrarios: str) -> list[str]:
    return [parametro_fijo, *arbitrarios]


def recorrer_parametros_clave(parametro_fijo: str, **kwords: str) -> dict[str, str]:
    resultado = {"parametro_fijo": parametro_fijo}
    resultado.update(kwords)
    return resultado
```

### Desempaquetado
```python
def calcular_descuento(importe: float, descuento: float) -> float:
    return importe - (importe * descuento / 100)

datos_lista = [1500, 10]
datos_dict = {"importe": 1500, "descuento": 10}

print(calcular_descuento(*datos_lista))
print(calcular_descuento(**datos_dict))
```

### Llamada dinamica segura
```python
from collections.abc import Callable


def llamada_dinamica(registro: dict[str, Callable], nombre: str, *args) -> str:
    funcion_obj = registro.get(nombre)
    if funcion_obj is None or not callable(funcion_obj):
        return "Funcion no encontrada"
    return str(funcion_obj(*args))
```

### Recursion simple
```python
def verificar_color_naranja(respuestas: list[str], intento: int = 0) -> str:
    if intento >= len(respuestas) or intento >= 3:
        return "Perdiste"
    if respuestas[intento].strip().lower() == "naranja":
        return "Ganaste"
    return verificar_color_naranja(respuestas, intento + 1)
```

### Idea clave
- Evita globals y locals para llamadas dinamicas.
- Prefiere un registro explicito de funciones.

## 4. Funciones integradas esenciales

```python
def ejemplos_conversiones() -> dict[str, object]:
    return {
        "int": int("10"),
        "float": float("10.5"),
        "str": str(123),
        "bin": bin(10),
        "oct": oct(10),
        "hex": hex(10),
        "bin_a_int": int("0b1010", 2),
        "oct_a_int": int("0o12", 8),
        "hex_a_int": int("0xa", 16),
        "abs": abs(-42),
        "round": round(3.14159, 2),
        "len": len("python"),
    }
```

## 5. Modulos, paquetes e importaciones

### Estructura minima de paquete
```text
paquete/
    __init__.py
    modulo1.py
    subpaquete/
        __init__.py
        modulo2.py
```

Nota: en Python actual, __init__.py puede estar vacio y sigue siendo valido.

### Formas recomendadas
```python
import math
import datetime as dt
from pathlib import Path
from math import pi as PI, sqrt as raiz


def ejemplo_import_local() -> str:
    from math import factorial
    return f"5! = {factorial(5)}"
```

### Reglas practicas
- No usar import *.
- Usa alias solo cuando aportan claridad.
- Mantener importaciones agrupadas al inicio (salvo casos puntuales).

## 6. Cadenas (string) - metodos mas utiles

### Formato y transformacion
```python
texto = "bienvenido a mi aplicacion"
print(texto.capitalize())
print(texto.lower())
print(texto.upper())
print(texto.swapcase())
print(texto.title())
```

### Alineacion y relleno
```python
titulo = "Factura"
print(titulo.center(20, "="))
print(titulo.ljust(20, "."))
print(titulo.rjust(20, "."))
print(str(1575).zfill(10))
```

### Busqueda y validacion
```python
cadena = "hola mundo"
print(cadena.count("o"))
print(cadena.find("mun"))
print(cadena.startswith("hola"))
print(cadena.endswith("mundo"))
print("abc123".isalnum())
print("abc".isalpha())
print("123".isdigit())
print("texto".islower())
print("TEXTO".isupper())
print("   ".isspace())
print("Hola Mundo".istitle())
```

### Sustitucion y division
```python
plantilla = "Hola, nombre"
print(plantilla.replace("nombre", "Ana"))
print("  sitio.com  ".strip())
print("a,b,c".split(","))
print("-".join(["2026", "04", "15"]))
```

## 7. Listas y tuplas

### Listas: agregar, quitar y ordenar
```python
nombres = ["Alvaro", "Miguel", "Edgardo"]
nombres.append("Jose")
nombres.extend(["Ricky", "Gerardo"])
nombres.insert(0, "Ana")

ultimo = nombres.pop()
eliminado = nombres.pop(1)
nombres.remove("Ricky")

nombres.sort()
nombres.sort(reverse=True)
nombres.reverse()
```

### Busqueda en listas
```python
datos = ["A", "B", "A", "C"]
print(datos.count("A"))
print(datos.index("B"))
```

### Tuplas y conversion
```python
tupla = (1, 2, 3)
lista = list(tupla)
tupla2 = tuple(lista)
```

### Operaciones generales
```python
lista1 = [1, 2, 3]
lista2 = [4, 5]
combinada = lista1 + lista2

print(max(combinada))
print(min(combinada))
print(len(combinada))
```

## 8. Diccionarios

### Creacion y actualizacion
```python
remera = {"color": "rosa", "marca": "Zara"}
remera["talle"] = "U"

extra = {"precio": 45}
remera.update(extra)
```

### Eliminacion y copia
```python
del remera["precio"]
copia = remera.copy()
remera.clear()
```

### fromkeys y setdefault
```python
base = dict.fromkeys(["color", "talle", "marca"], "N/D")
valor = base.setdefault("stock", 0)
```

### Lectura segura
```python
datos = {"color": "rosa", "marca": "Zara"}

print(datos.get("color"))
print(datos.get("stock", "sin stock"))

if "color" in datos:
    print("Existe la clave color")

for clave, valor in datos.items():
    print(clave, valor)

print(list(datos.keys()))
print(list(datos.values()))
print(len(datos))
```

## 9. Programacion orientada a objetos (POO)

### Modelo con dataclass
```python
from dataclasses import dataclass, field


@dataclass
class Antena:
    color: str = ""
    longitud: str = ""


@dataclass
class Pelo:
    color: str = ""
    textura: str = ""


@dataclass
class Ojo:
    forma: str = ""
    color: str = ""
    tamanio: str = ""


@dataclass
class Dedo:
    longitud: str = ""
    forma: str = ""
    color: str = ""


@dataclass
class Pie:
    forma: str = ""
    color: str = ""
    dedos: Dedo = field(default_factory=Dedo)


@dataclass
class Objeto:
    color: str = "verde"
    tamanio: str = "grande"
    aspecto: str = "feo"
    antenas: Antena = field(default_factory=Antena)
    ojos: Ojo = field(default_factory=Ojo)
    pelos: Pelo = field(default_factory=Pelo)

    def flotar(self) -> str:
        return "El objeto esta flotando"


@dataclass
class NuevoObjeto(Objeto):
    pie: Pie = field(default_factory=Pie)

    def saltar(self) -> str:
        return "El objeto salto"
```

### Idea clave
- dataclass reduce codigo repetido.
- field(default_factory=...) evita compartir el mismo objeto mutable entre instancias.

## 10. Libreria estandar para trabajo real

### os, sys, pathlib, subprocess, pdb
```python
import os
import sys
from pathlib import Path
import subprocess
import pdb

print(sys.version)

for clave, valor in os.environ.items():
    if clave.startswith("PY"):
        print(clave, valor)

ruta = Path(".") / "salida.txt"

resultado = subprocess.run(
    ["python", "--version"],
    check=True,
    capture_output=True,
    text=True,
)
print(resultado.stdout.strip())

# pdb.set_trace()  # activar solo cuando necesites depurar
```

### Idea clave
- Para rutas, prefiere pathlib.
- Para comandos de sistema, prefiere subprocess.run con check=True.
- Usa pdb solo en depuracion puntual.

## 11. Estructura recomendada de un script

```python
def main() -> None:
    print("Mi script inicia aqui")


if __name__ == "__main__":
    main()
```

### Idea clave
- Evita efectos secundarios al importar modulos.

## 12. Reglas de codigo limpio (resumen final)
- Python 3 siempre.
- Tipado cuando aclare intencion.
- Evitar duplicacion y codigo muerto.
- Preferir ejemplos ejecutables y simples.

## 13. Conjuntos (set y frozenset)

Los conjuntos son colecciones sin elementos repetidos y son muy utiles para operaciones matematicas de coleccion.

```python
# Inicializacion de un conjunto vacio
conjunto_vacio = set()  # Importante: usar {} crea un diccionario, no un conjunto

conjunto_a = {"a", "b", "c", "n", "k"}
conjunto_b = {"m", "w", "d", "e", "b"}

union = conjunto_a | conjunto_b
interseccion = conjunto_a & conjunto_b
solo_a = conjunto_a - conjunto_b
solo_b = conjunto_b - conjunto_a
diferencia_simetrica = conjunto_a ^ conjunto_b

print("Union:", sorted(union))
print("Interseccion:", sorted(interseccion))
print("Solo A:", sorted(solo_a))
print("Solo B:", sorted(solo_b))
print("Dif. simetrica:", sorted(diferencia_simetrica))

print("¿A es subconjunto de union?:", conjunto_a.issubset(union))
print("¿A y B son disconexos?:", conjunto_a.isdisjoint(conjunto_b))

conjunto = {1, 2, 3}
conjunto.add(4)
conjunto.discard(2)

inmutable = frozenset({1, 2, 3})
```

### Idea clave
- set elimina duplicados automaticamente.
- frozenset permite representar conjuntos inmutables.

## 14. Matrices con listas anidadas

```python
filas, columnas = 3, 3
matriz = [[0 for _ in range(columnas)] for _ in range(filas)]

contador = 1
for i in range(filas):
    for j in range(columnas):
        matriz[i][j] = contador
        contador += 1

for fila in matriz:
    print(*fila)
```

### Idea clave
- Las comprensiones de listas simplifican la inicializacion de matrices.
- print(*fila) mejora la legibilidad de salida.

## 15. filter y lambda (con alternativa recomendada)

filter con listas
```python
numeros = [11, 22, 33, 44, 55]
pares_filter = list(filter(lambda x: x % 2 == 0, numeros))
pares_comp = [x for x in numeros if x % 2 == 0]

print(pares_filter)
print(pares_comp)
```

filter con diccionarios
```python
# Dado un conjunto de numeros, y un numero aparte, devolver cual es el numero del conjunto mas cercano al dado.

numeros = [4, 6, 12, 15, 22]
diferencia = {}

numero = 9  # numero aparte

for i in numeros:
    if i < numero:
        diferencia[i] = numero - i
    else:
        diferencia[i] = i - numero

long_mas_cercana = min(diferencia.values())
valores_filtrados = dict(filter(lambda x: x[1] == long_mas_cercana, diferencia.items()))
resultados = list(valores_filtrados.keys())

print(f"{numero} -> {str(resultados)}")
```

### Idea clave
- filter funciona bien, pero la comprension suele ser mas clara para lectura rapida.

## 16. Ejercicio: numero mas cercano

### Version simple (un resultado)
```python
numeros = [4, 6, 12, 15, 22]
objetivo = 9

mas_cercano = min(numeros, key=lambda x: abs(x - objetivo))
print(f"{objetivo} -> {mas_cercano}")
```

### Version con empates (varios resultados)
```python
numeros = [4, 6, 12, 15, 22]
objetivo = 9

distancia_minima = min(abs(x - objetivo) for x in numeros)
empatados = [x for x in numeros if abs(x - objetivo) == distancia_minima]
print(f"{objetivo} -> {empatados}")
```

### Idea clave
- abs reduce condicionales y facilita comparaciones de cercania.

## 17. Numeros complejos

```python
z1 = 1 + 2j
z2 = complex(1, 1)  # Usando la funcion integrada

print(z1 * z2)
print(z1 / z2)
print(z1.real)
print(z1.imag)
```

### Idea clave
- Los complejos usan sufijo j en Python o la funcion `complex(real, imag)`.
- real e imag acceden a sus componentes.

## 18. exec y seguridad

```python
codigo = "resultado = a * x"
contexto_global = {"a": 8}
contexto_local = {"x": 15}

exec(codigo, contexto_global, contexto_local)
print(contexto_local["resultado"])
```

### Recomendacion de seguridad
- Evita ejecutar entradas de usuario con exec.
- Prefiere funciones normales si no necesitas ejecucion dinamica.

## 19. Graficacion rapida con matplotlib y numpy

```python
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 20, 100)
y = np.sin(x)

plt.figure(figsize=(8, 4))
plt.plot(x, y, label="sin(x)")
plt.title("Grafica de seno")
plt.xlabel("x")
plt.ylabel("y")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
```

### Idea clave
- numpy genera datos numericos eficientes.
- matplotlib ayuda a validar visualmente resultados.

## 20. Arbol binario con visualizacion en consola

```python
from dataclasses import dataclass
from typing import Optional
from rich import print
from rich.tree import Tree


@dataclass
class Node:
    data: int
    left: Optional["Node"] = None
    right: Optional["Node"] = None


def build_tree(node: Optional[Node]) -> Optional[Tree]:
    if node is None:
        return None

    tree = Tree(str(node.data))

    left_tree = build_tree(node.left)
    right_tree = build_tree(node.right)

    if left_tree is not None:
        tree.add(left_tree)
    if right_tree is not None:
        tree.add(right_tree)

    return tree
```

### Idea clave
- Mantener nombres correctos (right, no rigth) evita errores silenciosos.
- La recursividad es natural para estructuras de arbol.
