# Python Engineering, Data Science & AI

[![Python Version](https://img.shields.io/badge/Python-3.12%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Scikit-Learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)](https://www.tensorflow.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Google GenAI](https://img.shields.io/badge/Google_GenAI-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev/)
[![Package Manager](https://img.shields.io/badge/uv-Fast_Python_Tooling-DE5FE9?style=for-the-badge)](https://github.com/astral-sh/uv)

Repositorio centralizado que reúne implementaciones prácticas, proyectos aplicados, análisis exploratorio de datos (EDA), algoritmos de **Machine Learning**, prototipos con **Inteligencia Artificial Generativa** y aplicaciones web interactivas con **Streamlit**.

---

## Areas de Especializacion y Contenido

```
Dev-Python/
├── MachineLearning/     # Modelos supervisados, no supervisados, EDA y Deep Learning
├── ClassIA/             # Laboratorios practicos de IA (Clasificacion, Regresion, Optimizacion)
├── streamlit/           # Aplicaciones web interactivas y dashboards de datos
├── gemini-agent.ipynb   # Integracion con LLMs y agentes utilizando Google GenAI SDK
└── Docs/                # Documentacion tecnica, guias de consulta rapida y bases de datos
```

### 1. Machine Learning & Deep Learning (`/MachineLearning`)
Implementacion end-to-end de algoritmos clasicos y redes neuronales, incluyendo preprocesamiento de datos, validacion cruzada y evaluacion de metricas:
* **Aprendizaje Supervisado**:
  * **Regresion**: Regresion Lineal Simple y Multiple, Metricas de error ($R^2$, RMSE, MAE).
  * **Clasificacion**: Regresion Logistica, Arboles de Decision, Random Forest, Support Vector Machines (SVM), K-Nearest Neighbors (KNN).
* **Aprendizaje No Supervisado**: Clustering con K-Means y tecnicas de segmentacion.
* **Deep Learning**: Redes Neuronales Artificiales (ANN), funciones de activacion, optimizadores (Gradiente Descendente, Adam) con **TensorFlow / Keras**.
* **Visualizacion y EDA**: Analisis descriptivo con `Pandas`, `NumPy`, `Matplotlib`, `Seaborn` y `Plotly`.

### 2. Inteligencia Artificial Aplicada (`/ClassIA`)
* Laboratorios practicos orientados a problemas reales:
  * Modelos predictivos de clasificacion multiclase y binaria.
  * Problemas de optimizacion matematica y algoritmica.
  * Analisis de clustering y reduccion de dimensionalidad.

### 3. Agentes & IA Generativa (`gemini-agent.ipynb`)
* Integracion con la API de **Google GenAI** (`google-genai`).
* Diseno y estructuracion de agentes autonomos, prompts avanzados y manejo de flujos conversacionales automatizados.

### 4. Aplicaciones Web Interactivas (`/streamlit`)
* Desarrollo de micro-aplicaciones y dashboards analiticos para visualizacion de datos y despliegue rapido de prototipos interactivos.

### 5. Arquitectura, Documentacion & Bases de Datos (`/Docs`)
* Guias exhaustivas de referencia sobre buenas practicas en Python (POO, estructuras de datos avanzadas, tipado estatico, manejo de excepciones).
* Integracion y consultas con bases de datos relacionales (**SQLite**).

---

## Stack Tecnologico

| Dominio | Tecnologias / Librerias |
| :--- | :--- |
| **Lenguaje** | Python 3.12+ |
| **Gestion de Paquetes y Entorno** | `uv`, `pip`, `venv`, `pyproject.toml` |
| **Data Manipulation & Analysis** | `Pandas`, `NumPy` |
| **Machine Learning & AI** | `Scikit-Learn`, `TensorFlow`, `Google GenAI SDK` |
| **Visualizacion de Datos** | `Matplotlib`, `Seaborn`, `Plotly` |
| **Web Apps & UI** | `Streamlit` |
| **Bases de Datos & Utilidades** | `SQLite`, `python-dotenv`, `Kaggle API` |

---

## Instalacion y Puesta en Marcha

El proyecto esta configurado bajo estandares modernos de empaquetado de Python con soporte para el gestor de paquetes de alto rendimiento **`uv`** y `pip` estandar.

### Opcion A: Usando `uv` (Recomendado - Ultra Rapido)

```bash
# 1. Clonar el repositorio
git clone <URL_DEL_REPOSITORIO>
cd Dev-Python

# 2. Sincronizar el entorno virtual y dependencias
uv sync
```

---

## Variables de Entorno (Opcional)

Para ejecutar los notebooks de integracion con IA Generativa (`gemini-agent.ipynb`), configure un archivo `.env` en la raiz del proyecto:

```env
GEMINI_API_KEY=tu_api_key_aqui
```
