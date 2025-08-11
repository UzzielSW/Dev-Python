#!/usr/bin/env python3
"""
Script para eliminar todos los archivos .ini en el directorio actual y subdirectorios
"""

import os
import glob
from pathlib import Path

def eliminar_archivos_ini():
    """
    Elimina todos los archivos .ini en el directorio actual y subdirectorios
    """
    # Obtener el directorio actual
    directorio_actual = Path.cwd()
    print(f"Buscando archivos .ini en: {directorio_actual}")

    # Buscar todos los archivos .ini de forma recursiva
    archivos_ini = list(directorio_actual.rglob("*.ini"))

    if not archivos_ini:
        print("No se encontraron archivos .ini")
        return

    print(f"Se encontraron {len(archivos_ini)} archivo(s) .ini:")

    # Mostrar los archivos encontrados
    for archivo in archivos_ini:
        print(f"  - {archivo}")

    # Confirmar antes de eliminar
    respuesta = input("\n¿Estás seguro de que quieres eliminar todos estos archivos? (s/N): ")

    if respuesta.lower() in ['s', 'si', 'y', 'yes']:
        archivos_eliminados = 0

        for archivo in archivos_ini:
            try:
                archivo.unlink()  # Eliminar el archivo
                print(f"✓ Eliminado: {archivo}")
                archivos_eliminados += 1
            except PermissionError:
                print(f"✗ Error de permisos al eliminar: {archivo}")
            except FileNotFoundError:
                print(f"✗ Archivo no encontrado: {archivo}")
            except Exception as e:
                print(f"✗ Error al eliminar {archivo}: {e}")

        print(f"\nProceso completado. {archivos_eliminados} archivo(s) eliminado(s).")
    else:
        print("Operación cancelada.")

def eliminar_ini_sin_confirmacion():
    """
    Elimina todos los archivos .ini sin pedir confirmación (útil para scripts automatizados)
    """
    directorio_actual = Path.cwd()
    archivos_ini = list(directorio_actual.rglob("*.ini"))

    if not archivos_ini:
        print("No se encontraron archivos .ini")
        return

    archivos_eliminados = 0

    for archivo in archivos_ini:
        try:
            archivo.unlink()
            print(f"✓ Eliminado: {archivo}")
            archivos_eliminados += 1
        except Exception as e:
            print(f"✗ Error al eliminar {archivo}: {e}")

    print(f"Proceso completado. {archivos_eliminados} archivo(s) eliminado(s).")

if __name__ == "__main__":
    print("=== ELIMINADOR DE ARCHIVOS .INI ===\n")

    # Verificar si se ejecuta con argumento --force
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--force":
        print("Modo automático activado (sin confirmación)")
        eliminar_ini_sin_confirmacion()
    else:
        eliminar_archivos_ini()
