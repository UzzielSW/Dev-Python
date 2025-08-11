# Scripts para Eliminar Archivos .INI

Este directorio contiene scripts para eliminar todos los archivos `.ini` en el directorio actual y sus subdirectorios de forma recursiva.

## Archivos Disponibles

### 1. `eliminar_ini.py` - Script de Python
Script de Python que elimina archivos `.ini` de forma segura con confirmación.

**Características:**
- ✅ Búsqueda recursiva en todos los subdirectorios
- ✅ Confirmación antes de eliminar
- ✅ Manejo de errores
- ✅ Modo automático disponible

**Uso:**
```bash
# Modo interactivo (con confirmación)
python eliminar_ini.py

# Modo automático (sin confirmación)
python eliminar_ini.py --force
```

### 2. `eliminar_ini.ps1` - Script de PowerShell
Script de PowerShell optimizado para Windows con colores y opciones avanzadas.

**Características:**
- ✅ Búsqueda recursiva en todos los subdirectorios
- ✅ Colores en la terminal
- ✅ Modo simulación disponible
- ✅ Modo automático disponible
- ✅ Manejo de errores detallado

**Uso:**
```powershell
# Modo interactivo (con confirmación)
.\eliminar_ini.ps1

# Modo automático (sin confirmación)
.\eliminar_ini.ps1 -Force

# Modo simulación (solo muestra qué se haría)
.\eliminar_ini.ps1 -WhatIf

# Ver archivos ocultos con información de atributos
.\eliminar_ini.ps1 -WhatIf -IncludeHidden

# Eliminar archivos ocultos (con confirmación)
.\eliminar_ini.ps1 -IncludeHidden

# Eliminar archivos ocultos sin confirmación
.\eliminar_ini.ps1 -Force -IncludeHidden
```

## Funcionalidades

### Búsqueda Recursiva
- Busca archivos `.ini` en el directorio actual
- Busca en todos los subdirectorios de forma recursiva
- Muestra la lista completa antes de proceder

### Seguridad
- **Confirmación requerida** por defecto
- Modo automático disponible para scripts
- Modo simulación en PowerShell para ver qué se haría

### Manejo de Errores
- Captura errores de permisos
- Captura archivos no encontrados
- Continúa con el resto de archivos si hay errores
- Reporte final de éxitos y errores

## Ejemplos de Uso

### Eliminar archivos .ini en el directorio actual
```bash
# Con Python
python eliminar_ini.py

# Con PowerShell
.\eliminar_ini.ps1
```

### Automatizar en scripts
```bash
# Python - sin confirmación
python eliminar_ini.py --force

# PowerShell - sin confirmación
.\eliminar_ini.ps1 -Force
```

### Ver qué se eliminaría (solo PowerShell)
```powershell
.\eliminar_ini.ps1 -WhatIf
```

## Requisitos

### Para Python:
- Python 3.6 o superior
- No requiere dependencias adicionales

### Para PowerShell:
- PowerShell 5.1 o superior
- Windows 10/11 o Windows Server 2016+

## Notas Técnicas

- Los scripts usan `Path.rglob()` en Python y `Get-ChildItem -Recurse` en PowerShell
- Se manejan errores de permisos y archivos no encontrados
- El proceso continúa aunque algunos archivos fallen
- Se proporciona un reporte detallado al final
