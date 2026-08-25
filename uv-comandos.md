# Guía de Comandos Principales de UV

> **UV** es un gestor de paquetes y entornos virtuales extremadamente rápido para Python, desarrollado por Astral. Reemplaza a `pip`, `venv`, `pip-tools` y `virtualenv` con una única herramienta escrita en Rust.


## ⚡ Comandos Equivalentes: UV vs Pip/Venv

| Tarea | Pip / Venv | UV |
| --- | --- | --- |
| Crear entorno | `python -m venv .venv` | `uv venv` |
| Activar entorno | `source .venv/bin/activate` | *(no necesario)* |
| Instalar paquete | `pip install requests` | `uv pip install requests` |
| Desinstalar | `pip uninstall requests` | `uv pip uninstall requests` |
| Listar paquetes | `pip list` | `uv pip list` |
| Freeze | `pip freeze > requirements.txt` | `uv pip freeze > requirements.txt` |
| Compilar deps | `pip-compile requirements.in` | `uv pip compile requirements.in` |
| Sincronizar | `pip-sync requirements.txt` | `uv pip sync requirements.txt` |
| Ejecutar script | `python script.py` | `uv run script.py` |
| Instalar Python | `pyenv install 3.11` | `uv python install 3.11` |
| Comando de instalación (global)| `pipx install <herramienta>` | `uv tool install <herramienta>` |
| Ejecución efímera (sin instalar) | `pipx run <herramienta>` | `uvx <herramienta>` |

---
## 📦 Instalación

```bash
# macOS y Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# Verificar instalación
uv --version
```

---
## 💡 Consejos Prácticos

1. **No necesitas activar el entorno**: `uv pip install` detecta automáticamente `.venv` en el directorio actual.
2. **Compatibilidad**: UV es compatible con `requirements.txt`, `pyproject.toml`, `setup.py` y `setup.cfg`.
3. **Reemplazo directo**: En la mayoría de casos, puedes reemplazar `pip` por `uv pip` y `python -m venv` por `uv venv`.
4. **Proyectos modernos**: Usa `uv init` y `uv add` para gestión de proyectos con `pyproject.toml` y `uv.lock`.

---

## 🚀 Gestión de Proyectos

### Inicializar un proyecto
```bash
uv init                    # Crear proyecto en directorio actual
uv init mi-proyecto        # Crear nuevo directorio con proyecto
uv init --python 3.11      # Especificar versión de Python
```

### Ejecutar scripts Python
```bash
uv run script.py           # Ejecutar script (crea entorno virtual si es necesario)
uv run python script.py    # Ejecutar con intérprete específico
uv run --python 3.10 script.py
```

---

## 🐍 Gestión de Python

### Instalar versiones de Python
```bash
uv python install 3.11     # Instalar Python 3.11
uv python install 3.10 3.12 # Instalar múltiples versiones
uv python list             # Listar versiones disponibles/instaladas
uv python find             # Mostrar ruta del intérprete activo
```

---

## 📋 Gestión de Dependencias (Reemplaza a pip)

`uv add` gestiona las dependencias declarativas de un proyecto modificando sus archivos de configuración, mientras que `uv pip install` funciona como un reemplazo directo y ultrarrápido del comando tradicional `pip install`.
| Criterio | `uv add` | `uv pip install` |
| --- | --- | --- |
| **Modifica `pyproject.toml**` | Sí (añade la lista de dependencias) | No |
| **Actualiza `uv.lock**` | Sí (garantiza reproducibilidad) | No |
| **Enfoque principal** | Gestión moderna de proyectos con `uv` | Capa de compatibilidad con `pip` |
| **Entorno destino** | El entorno `.venv` del proyecto | Entorno virtual activo (o sistema con `--system`) |
| **Casos de uso** | Desarrollo diario de proyectos | Scripts rápidos, CI/CD legado o migración desde `pip` |
**Cuándo usar cada uno:**

* **`uv add <paquete>`**: Es la vía nativa recomendada al desarrollar aplicaciones o librerías. Al ejecutarlo, `uv` descarga e instala el paquete en `.venv`, declara la dependencia en `pyproject.toml` y fija la versión exacta en `uv.lock`. Esto asegura que cualquier colaborador o servidor pueda replicar tu entorno exacto ejecutando `uv sync`.
* **`uv pip install <paquete>`**: Es un comando de bajo nivel diseñado para interactuar con entornos virtuales al estilo tradicional. Modifica directamente el entorno Python activo sin registrar nada en la configuración del proyecto. Es ideal si ejecutas pipelines de integración continua basados únicamente en `requirements.txt` o si quieres probar algo rápido en un entorno virtual aislado.

Para proyectos nuevos gestionados con `uv`, prioriza siempre **`uv add`**. Reserva **`uv pip install`** principalmente para scripts o flujos de trabajo heredados.

### Instalar paquetes
```bash
uv pip install requests                    # Instalar un paquete
uv pip install requests==2.31.0            # Versión específica
uv pip install -r requirements.txt         # Desde archivo de requisitos
uv pip install -e .                        # Instalar en modo editable (desarrollo)
uv pip install ".[dev]"                    # Instalar con extras (ej. dependencias de desarrollo)
```

### Desinstalar paquetes
```bash
uv pip uninstall requests                  # Eliminar un paquete
uv pip uninstall requests numpy pandas     # Eliminar múltiples paquetes
```

### Listar paquetes instalados
```bash
uv pip list                                # Mostrar paquetes instalados
uv pip list --outdated                     # Mostrar paquetes con actualizaciones disponibles
uv pip freeze                              # Generar requirements.txt
uv pip freeze > requirements.txt           # Exportar a archivo
```

Para listar las dependencias de un proyecto gestionadas con **`uv add`**, el comando recomendado es **`uv tree`**, mientras que para inspeccionar el entorno físico modificado con **`uv pip install`**, debes usar **`uv pip list`**.

* **`uv tree` (Para `uv add`)**: Muestra un árbol visual con las dependencias directas declaradas en tu `pyproject.toml` y sus subdependencias trazadas en `uv.lock`. Te permite ver la estructura limpia del proyecto sin saturarte de librerías secundarias.
* **`uv pip list` (Para `uv pip install`)**: Lista de forma plana todos los paquetes físicos instalados en el entorno virtual activo (`.venv`), con su versión actual. *(Nota: Aquí aparecerán también los paquetes instalados por `uv add`, ya que ambos residen en el mismo entorno).*

### Mostrar información de un paquete
```bash
uv pip show requests                       # Información detallada del paquete
```

### Actualizar paquetes
```bash
uv pip install --upgrade requests            # Actualizar un paquete
uv pip install --upgrade -r requirements.txt # Actualizar todos desde requirements
```

---

## 🔗 Compilar Dependencias (Reemplaza a pip-tools)

### Generar archivo lock
```bash
uv pip compile requirements.in -o requirements.txt      # Compilar dependencias
uv pip compile pyproject.toml -o requirements.txt       # Desde pyproject.toml
uv pip compile requirements.in --upgrade                # Actualizar todas las dependencias
uv pip compile requirements.in --upgrade-package requests # Actualizar paquete específico
```

### Sincronizar entorno
```bash
uv pip sync requirements.txt               # Instalar exactamente lo que dice requirements.txt
uv pip sync requirements.txt --python .venv/bin/python  # Sincronizar entorno específico
```

---

## 🔒 Entornos Virtuales (Reemplaza a venv/virtualenv)
**No son necesarios**, uv crea automaticamente el entorno virtual cuando se agregan dependencias `uv add` o cuando se ejecuta un proyecto se instalan las dependencias y se crea tambien el entorno virtual.

### Crear entorno virtual
```bash
uv venv                                    # Crear entorno '.venv' con Python por defecto
uv venv mi-env                             # Crear entorno con nombre personalizado
uv venv --python 3.11                      # Crear con versión específica de Python
uv venv --python python3.11                # Usar ruta específica del intérprete
```

### Activar entorno virtual
```bash
# Linux/macOS
source .venv/bin/activate

# Windows (CMD)
.venv\Scripts\activate.bat

# Windows (PowerShell)
.venv\Scripts\Activate.ps1
```

> **Nota:** `uv` no requiere activar el entorno para instalar paquetes, agregar dependencias o ejecutar.

---

## 🛠️ Gestión de Proyectos con `pyproject.toml`

### Añadir dependencias al proyecto
```bash
uv add requests                            # Añadir dependencia
uv add --dev pytest                        # Añadir dependencia de desarrollo
uv add --group docs mkdocs                 # Añadir a grupo específico
uv add "requests>=2.31.0"                  # Con restricción de versión
uv tree                                    # Listar dependencias
```

### Eliminar dependencias
```bash
uv remove requests                         # Eliminar dependencia
uv remove --dev pytest                     # Eliminar de dependencias de desarrollo
```

### Sincronizar entorno del proyecto
```bash
uv sync                                    # Sincronizar con pyproject.toml
uv sync --dev                              # Incluir dependencias de desarrollo
uv sync --no-dev                           # Excluir dependencias de desarrollo
uv sync --frozen                           # Usar uv.lock sin actualizar
```

### Bloquear versiones (lock)
```bash
uv lock                                    # Generar/actualizar uv.lock
uv lock --upgrade                          # Actualizar todas las dependencias bloqueadas
```

---

## 🧪 Testing y Desarrollo

### Ejecutar herramientas sin instalar globalmente
```bash
uv run pytest                              # Ejecutar pytest (se instala temporalmente)
uv run black .                             # Formatear código con black
uv run ruff check .                        # Linting con ruff
uv run mypy .                              # Type checking con mypy
uv run --with pytest pytest tests/         # Ejecutar con dependencia temporal
```

### Ejecutar en entorno aislado
```bash
uv run --isolated script.py                # Ejecutar sin acceso al entorno del proyecto
```

### Instalar Tools en entorno aislado
`uv tool` (o `uvx`) es la alternativa moderna y ultrarrápida a `pipx` para instalar y ejecutar aplicaciones de línea de comandos (CLI) escritas en Python dentro de entornos aislados.

| Criterio | `pipx` | `uv` (`uv tool` / `uvx`) |
| --- | --- | --- |
| **Comando de instalación** | `pipx install <herramienta>` | `uv tool install <herramienta>` |
| **Ejecución efímera (sin instalar)** | `pipx run <herramienta>` | `uvx <herramienta>` |
| **Actualización de herramientas** | `pipx upgrade-all` | `uv tool upgrade --all` |
| **Gestión del intérprete Python** | Requiere que el Python necesario esté en el sistema | Descarga e instala automáticamente el intérprete de Python necesario |

**Diferencias clave:**

* **Ejecución al vuelo (`uvx`)**: Es equivalente a `npx` en Node.js. Al ejecutar `uvx ruff check .`, `uv` crea un entorno temporal en milisegundos, corre la herramienta y limpia la caché.

---

## 🧹 Limpieza y Mantenimiento

```bash
uv cache dir                               # Mostrar directorio de caché
uv cache clean                             # Limpiar caché
uv cache prune                             # Eliminar paquetes no utilizados del caché
uv venv --clear                            # Crear entorno limpio (sin paquetes del sistema)
```

---


