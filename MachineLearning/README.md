# Machine Learning y Deep Learning en Python

Guía integral y estructurada de conceptos fundamentales, librerías esenciales, algoritmos de Machine Learning y bases de Deep Learning con redes neuronales.

---

## Indice
1. [¿Qué es el Machine Learning?](#qué-es-el-machine-learning)
   - [Proceso de Machine Learning](#proceso-de-machine-learning)
2. [Ecosistema de Librerías en Python](#ecosistema-de-librerías-en-python)
3. [Tipos de Aprendizaje](#tipos-de-aprendizaje)
4. [Algoritmos de Machine Learning](#algoritmos-de-machine-learning)
   - [Aprendizaje Supervisado](#aprendizaje-supervisado)
   - [Aprendizaje No Supervisado](#aprendizaje-no-supervisado)
5. [Deep Learning y Redes Neuronales](#deep-learning-y-redes-neuronales)
   - [Neurona Biológica vs. Perceptrón](#neurona-biológica-vs-perceptrón)
   - [Redes Neuronales Artificiales (ANN)](#redes-neuronales-artificiales-ann)
   - [Funciones de Activación](#funciones-de-activación)
   - [Funciones de Coste / Pérdida](#funciones-de-coste--pérdida)
   - [Optimización: Gradiente Descendente](#optimización-gradiente-descendente)
6. [Herramientas y Recursos](#herramientas-y-recursos)

---

## ¿Qué es el Machine Learning?

El **Machine Learning** (Aprendizaje Automático) es una rama de la Inteligencia Artificial y de las ciencias de la computación cuyo objetivo es desarrollar técnicas y modelos que permitan a los ordenadores aprender patrones a partir de los datos y tomar decisiones o predicciones sin ser explícitamente programados para cada regla.

* **Automatización del análisis**: Construye modelos analíticos a partir del reconocimiento de patrones.
* **Generalización**: Capacidad del modelo para predecir con precisión sobre datos nuevos nunca antes vistos.

### Proceso de Machine Learning

El flujo habitual de un proyecto de Machine Learning sigue un ciclo estructurado:

![Procesos de Machine Learning](./.images/Proceso_ML_ZONE.png)

1. **Definición del problema y recopilación de datos**: Obtención de datos brutos de diversas fuentes.
2. **Limpieza y preprocesamiento (EDA)**: Tratamiento de valores nulos, escalado, codificación de variables categóricas e ingeniería de características (*Feature Engineering*).
3. **División de datos**: Separación en conjuntos de entrenamiento (*Train*), validación (*Validation*) y prueba (*Test*).
4. **Entrenamiento del modelo**: Selección del algoritmo y ajuste con los datos de entrenamiento.
5. **Evaluación**: Medición del rendimiento con métricas apropiadas (Precisión, Recall, F1-Score, RMSE, $R^2$, etc.).
6. **Optimización e hiperparámetros**: Ajuste fino para evitar sobreajuste (*overfitting*) o subajuste (*underfitting*).
7. **Despliegue y monitorización**: Puesta en producción del modelo y seguimiento de su rendimiento continuo.

---

## Ecosistema de Librerías en Python

Python cuenta con un ecosistema robusto de bibliotecas especializadas para cada fase del ciclo de datos y aprendizaje automático:

* **NumPy**: Biblioteca fundamental para la computación científica. Agrega soporte para vectores, matrices multidimensionales y una amplia colección de funciones matemáticas de alto rendimiento.
* **Pandas**: Construida sobre NumPy, proporciona estructuras de datos de alto nivel como **Series** (1D) y **DataFrames** (2D). Permite la carga, manipulación, limpieza, preparación, agrupación, combinación (*merge/join*) y análisis de datos desde múltiples fuentes (archivos CSV, Excel, bases de datos SQL, JSON, páginas web HTML).
* **Matplotlib**: Biblioteca base para la generación de gráficos estáticos, multigráficos, figuras personalizadas y visualizaciones a partir de listas o arrays numéricos.
* **Seaborn**: Biblioteca de visualización de datos estadísticos construida sobre Matplotlib. Ofrece una interfaz de alto nivel y estilos atractivos por defecto para gráficos complejos (mapas de calor, diagramas de dispersión con regresión, distribuciones).
* **Scikit-Learn (`sklearn`)**: Paquete principal para Machine Learning clásico. Contiene implementaciones eficientes de algoritmos de clasificación, regresión, clustering y reducción de dimensionalidad, además de utilidades para validación cruzada y preprocesamiento.
  - *Instalación*: `pip install scikit-learn` o `conda install -c anaconda scikit-learn`.
* **TensorFlow**: Plataforma de código abierto para Machine Learning y Deep Learning desarrollada por Google. Permite diseñar, entrenar y desplegar redes neuronales profundas con aceleración en CPU, GPU y **TPU** (*Tensor Processing Unit*, acelerador de IA programable de alto rendimiento).

---

## Tipos de Aprendizaje

Los algoritmos de Machine Learning se clasifican según la forma en que reciben y procesan la información:

| Tipo de Aprendizaje | Descripción | Datos de Entrada | Objetivo Principal |
| :--- | :--- | :--- | :--- |
| **Supervisado** | El modelo aprende a partir de datos previamente etiquetados con entradas y salidas conocidas. | Pares entrada-salida $(X, y)$ | Predecir valores continuos (**Regresión**) o categorías discretas (**Clasificación**). |
| **No Supervisado** | El modelo descubre patrones intrínsecos, agrupaciones o estructuras ocultas sin necesidad de etiquetas previas. | Solo entradas $(X)$ | Agrupamiento (**Clustering**), reducción de dimensionalidad o detección de anomalías. |
| **Por Refuerzo** | Un agente interactúa con un entorno y aprende mediante prueba y error, en función de recompensas y penalizaciones por el éxito o fracaso de sus acciones. | Estados, acciones y recompensas | Aprender políticas de comportamiento óptimas para maximizar la recompensa acumulada. |

---

## Algoritmos de Machine Learning

### Aprendizaje Supervisado

#### 1. Regresión Lineal
* Modela la relación entre una o varias variables independientes explicativas ($X$) y una variable dependiente continua ($y$).
* Traza una recta o hiperplano que describe la tendencia central del conjunto de datos, minimizando la distancia cuadrática entre las observaciones y la línea de regresión.

#### 2. Regresión Logística
* A pesar de su nombre, se utiliza principalmente para problemas de **clasificación** (binaria y multiclase).
* Modela la probabilidad de que una muestra pertenezca a una categoría específica mediante una función logística/sigmoide (valores de salida entre 0 y 1).
* **Ejemplos de clasificación binaria**: Detección de correos válidos vs. spam, aprobación de préstamos bancarios (pagará / no pagará), diagnóstico médico (presenta enfermedad / no la presenta).

#### 3. K Vecinos más Próximos (K-Nearest Neighbors - KNN)
* Algoritmo de clasificación y regresión basado en la proximidad geométrica en el espacio de características.
* Estima la probabilidad de que un elemento pertenezca a una clase $C$ evaluando la cercanía con sus $k$ ejemplos de entrenamiento más próximos (*vecinos*).

#### 4. Árboles de Decisión (Decision Trees)
* Modelo predictivo que organiza las decisiones en estructuras de diagramas de árbol con reglas lógicas sucesivas.
* Dado un conjunto de datos, categoriza una serie de condiciones que ocurren de forma jerárquica para resolver problemas de clasificación o regresión de manera altamente interpretable.

#### 5. Bosques Aleatorios (Random Forest)
* Algoritmo de ensamble (*Ensemble Learning*) que combina múltiples árboles de decisión independientes entrenados con subconjuntos aleatorios de datos y variables.
* Cada árbol emite una predicción individual y se combinan las decisiones (mediante votación mayoritaria en clasificación o promedio en regresión) para seleccionar el resultado final.
* **Características y ventajas**:
  - Es uno de los algoritmos de clasificación con mayor precisión y robustez contra el sobreajuste (*overfitting*).
  - Funciona de forma muy eficiente con bases de datos grandes.
  - Es capaz de manejar cientos de variables de entrada (*features*) sin requerir reducción previa de dimensiones.

#### 6. Máquinas de Vectores de Soporte (Support Vector Machine - SVM)
* Algoritmo para resolver problemas de clasificación y regresión que busca encontrar el **hiperplano de separación óptimo** que maximiza el margen entre las distintas clases.
* Los puntos de muestra más cercanos al hiperplano que delimitan el margen se denominan **vectores de soporte**.
* Permite clasificar relaciones complejas no lineales mediante el uso de funciones kernel.

---

### Aprendizaje No Supervisado

#### 1. Algoritmo de K-Medias (K-Means Clustering)
* Algoritmo de aprendizaje no supervisado para resolver problemas de agrupación (*clustering*).
* Tiene como objetivo particionar un conjunto de $n$ observaciones en $k$ grupos o clústeres disjuntos, donde cada observación es asignada al grupo cuyo valor medio (centroide) es más cercano.
* **Casos de uso**: Segmentación de clientes, agrupamiento de documentos, compresión de color en imágenes.

---

## Deep Learning y Redes Neuronales

El **Deep Learning** (Aprendizaje Profundo) es una rama avanzada del Machine Learning basada en el uso de **Redes Neuronales Artificiales** de múltiples capas (*capas profundas*) para extraer representaciones y patrones complejos a partir de grandes volúmenes de datos.

### Neurona Biológica vs. Perceptrón

El marco teórico de las redes neuronales artificiales parte de una analogía con el sistema nervioso biológico:

#### Neurona Biológica
* Componente principal del sistema nervioso encargado de recibir, procesar y transmitir información:
  * **Soma**: Cuerpo celular que alberga el núcleo y procesa los estímulos.
  * **Dendritas**: Prolongaciones cortas que reciben señales de entrada procedentes de otras neuronas y las transmiten al soma.
  * **Axón**: Prolongación conductora que transmite el impulso de salida hacia neuronas contiguas.

![Una Neurona](./.images/una_neurona.gif)

#### Perceptrón (Neurona Artificial)
* Unidad básica de procesamiento en una red neuronal artificial.
* Estructura del perceptrón:
  * **Canales de entrada ($x_1, x_2, \dots, x_n$)**: Análogos a las dendritas.
  * **Pesos de enlace ($w_1, w_2, \dots, w_n$) y Sesgo (*bias*, $b$)**: Regulan la intensidad o influencia de cada entrada.
  * **Función de activación ($\sigma$)**: Análoga al procesamiento en el soma/núcleo.
  * **Canal de salida ($\hat{y}$ / $a$)**: Análogo al axón.

![Perceptron](./.images/perceptron_5_unidades.png)

#### Representación Matemática del Perceptrón
1. **Combinación lineal**: $z = \sum_{i=1}^{n} (w_i \cdot x_i) + b = (w_1 x_1 + w_2 x_2 + \dots + w_n x_n) + b$
2. **Transformación no lineal (Salida)**: $a = \sigma(z)$

![Representacion Matematica](./.images/repre_mat.png)

---

### Redes Neuronales Artificiales (ANN)

* Una red neuronal artificial consiste en un conjunto de perceptrones organizados en capas e interconectados mediante enlaces ponderados (*pesos*).
* La información ingresa por la **capa de entrada**, atraviesa una o más **capas ocultas** (donde se aplican multiplicaciones de pesos, sumas y funciones de activación) y genera un resultado en la **capa de salida**.

---

### Funciones de Activación

La **función de activación** sirve para definir el valor de salida de una neurona a partir de sus entradas, introduciendo no linealidad al modelo para resolver problemas complejos:

* **Sigmoide**: Transforma las entradas a una escala continua $(0, 1)$, donde valores altos tienden a 1 y valores muy negativos tienden a 0. Ideal para clasificaciones binarias en la capa de salida.
* **Tanh (Tangente Hiperbólica)**: Transforma las entradas a una escala $(-1, 1)$, centrando los datos en torno a cero.
* **ReLU (Unidad Lineal Rectificada)**: Anula los valores negativos fijándolos en cero ($f(z) = \max(0, z)$) y mantiene invariantes los valores positivos. Es la más utilizada en capas ocultas por su velocidad y eficiencia en el cálculo del gradiente.
* **Leaky ReLU**: Modifica ReLU multiplicando los valores negativos por un coeficiente reducido ($\alpha \approx 0.01$) en lugar de anularlos, previniendo neuronas inactivas (*muertas*).
* **Softmax**: Convierte un vector de salidas en una distribución de probabilidades donde la suma de todas las salidas es igual a 1 ($100\%$). Se utiliza en la capa de salida para clasificación multiclase.

---

### Funciones de Coste / Pérdida

Las **funciones de coste** miden cuantitativamente la distancia o error entre el valor estimado por la red neuronal ($a$) y el valor real ($y$):

* **Variables principales**:
  * $y$: Valor real o etiqueta objetivo.
  * $a$: Valor estimado o predicción de la red neuronal.
  * $w$: Pesos de los enlaces.
  * $x$: Entradas de la neurona.
  * $b$: Sesgo (*bias*).
  * $z$: Valor ponderado previo a la activación ($z = w \cdot x + b$).

#### Tipos de funciones de coste:
1. **Función de Coste Cuadrático (MSE - Mean Squared Error)**:
   * Los errores se elevan al cuadrado: $C = \frac{1}{n} \sum (y - a)^2$.
   * Penaliza fuertemente discrepancias grandes, aunque puede ralentizar la velocidad de aprendizaje si los gradientes se saturan.
2. **Función de Entropía Cruzada (Cross-Entropy)**:
   * Cuanto mayor es la diferencia entre el valor real y la predicción, mayor es la corrección aplicada.
   * Proporciona un aprendizaje más rápido y estable en redes neuronales de clasificación.
   * Fórmula binaria: $C = -\frac{1}{n} \sum \left[ y \ln(a) + (1 - y) \ln(1 - a) \right]$.

---

### Optimización: Algoritmo del Gradiente Descendente

El **Gradiente Descendente** (*Gradient Descent*) es el algoritmo de optimización encargado de encontrar los valores de los pesos ($W$) y sesgos ($b$) que minimizan el valor de la función de coste ($C$):
* Calcula la pendiente (derivada parcial) de la función de coste respecto a cada parámetro.
* Actualiza los pesos de forma iterativa en la dirección opuesta al gradiente hasta converger en el valor mínimo óptimo.

---

## Herramientas y Recursos

* **[TensorFlow Playground](https://playground.tensorflow.org/#activation=tanh&batchSize=10&dataset=circle&regDataset=reg-plane&learningRate=0.03&regularizationRate=0&noise=0&networkShape=4,2&seed=0.81722&showTestData=false&discretize=false&percTrainData=50&x=true&y=true&xTimesY=false&xSquared=false&ySquared=false&cosX=false&sinX=false&cosY=false&sinY=false&collectStats=false&problem=classification&initZero=false&hideText=false)**: Entorno interactivo y visual para experimentar con redes neuronales, arquitecturas, funciones de activación e hiperparámetros en tiempo real desde el navegador.
