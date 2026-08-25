# Laboratorio 3 - Clasificación y Regresión

> En este laboratorio, se aplicarán técnicas de aprendizaje supervisado: **clasificación y regresión**. Estos enfoques son ampliamente utilizados en sistemas inteligentes para predecir categorías o valores numéricos a partir de datos.

> [!IMPORTANT] Se trabajará con datasets reales, similares a los utilizados en proyectos profesionales de Ciencia de Datos. 

## Marco Teorico

1. **Clasificación:** Es una técnica que permite asignar una etiqueta o categoría a un dato. Ejemplo: detectar si un correo es spam o no.

2. **Regresión:** Es una técnica que permite predecir valores numéricos continuos. Ejemplo: predecir el precio de una casa.

### Conceptos Adicionales:

1. **Variables predictoras (Features)**: Son las variables que se utilizan para predecir la variable objetivo. En el caso del dataset Titanic, las variables predictoras son: `Pclass`, `Sex`, `Age`, `SibSp`, `Parch`, `Fare`, `Embarked`.

2. **Variable objetivo (Target)**: Es la variable que se quiere predecir. En el caso del dataset Titanic, la variable objetivo es: `Survived`.

3. **Dataset de entrenamiento**: Es el conjunto de datos que se utiliza para entrenar el modelo. En este caso, es el archivo `train_titanic.csv`.

4. **Dataset de prueba**: Es el conjunto de datos que se utiliza para evaluar el modelo. En este caso, es el archivo `test_titanic.csv`.

5. **División de datos**: Es el proceso de dividir el dataset en entrenamiento y prueba. En este caso, se divide el dataset en entrenamiento (80%) y prueba (20%).

6. **Aleatoriedad**: Es el proceso de dividir el dataset de manera aleatoria. En este caso, se utiliza `random_state=42` para asegurar que los datos se dividan de la misma manera cada vez que se ejecuta el código.

### Requisitos:
- Conocimientos de Python y estadística
- Manejo de estructuras de datos (listas, arrays, DataFrames) 
- Tener instalado:
  - Python 3.x o superior
  - Jupyter Notebook
  - Librerías: `pip install numpy pandas matplotlib seaborn scikit-learn kaggle`


### Pasos a seguir en cada tipo de problema:
1. Descargar datos desde Kaggle.
2. Cargar datasets en Python. 
3. Limpiar y preparar datos. 
4. Entrenar modelos de clasificación y regresión. 
5. Evaluar resultados.

### Actividad 1
1. **Cambia el modelo a:** 
    * **LogisticRegression**
    * **KNN** 
2. **¿Cuál tiene mejor desempeño?** 

## Parte 1: Clasificación (Dataset Titanic)
**Problema**: Predecir si un pasajero sobrevivió o no.
**Descargar Dataset**: [Titanic](https://www.kaggle.com/competitions/titanic/data)

- Archivo de codigo: **Titanic.ipynb**
- Archivo para entrenamiento: **train_titanic.csv**
- Archivo de prueba: **test_titanic.csv**

### Explicación del codigo paso a paso

1. **Carga de datos**: Se carga el dataset Titanic en un DataFrame de pandas. Se muestran las primeras filas del DataFrame.

```python
import pandas as pd

# Cargar el dataset
df = pd.read_csv('train_titanic.csv')

print(df.head()) # primeras 5 filas
print("-"*80)
print(df.tail()) # ultimas 5 filas
```

2. **Exploración de datos**: Se realiza una exploración de los datos para entender mejor el dataset.

```python
# Mostrar información general del dataset
print(df.info())

# Exploración de datos
print(df.describe())

# Imprimir datos nulos
print(df.isnull().sum())
```

3. **Limpieza de datos**: Se eliminan los datos nulos y se convierten las variables categóricas a numéricas.

```python
## Rellenar valores nulos
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Embarked"].fillna(df["Embarked"].mode()[0], inplace=True)

# Eliminar columnas irrelevantes
df = df.drop(["Cabin", "Name", "Ticket"], axis=1, inplace=True)
```

4. **Convertir variables categóricas a numéricas**: Esto se hace para que el modelo pueda entender las variables categóricas.

```python
df = pd.get_dummies(df, drop_first=True)

# Mostrar el DataFrame (comentar o eliminar si se desea)
print(df.head())
```

5. **Definir variables predictoras y objetivo**: Se define las variables predictoras y objetivo, y se divide el dataset en entrenamiento y prueba. Esto se hace para que el modelo pueda aprender de los datos y evaluar su desempeño.

```python
from sklearn.model_selection import train_test_split

# Definición de variables predictoras y objetivo
X = df.drop("Survived", axis=1)
y = df["Survived"]

# División del dataset en entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# Mostrar el tamaño de los datasets
print(X_train.shape)
print(X_test.shape)
print(y_train.shape)
print(y_test.shape)
```

6. **Estandarizar los datos**: Esto se hace para que las variables tengan la misma escala, lo que mejora el rendimiento del modelo. 

```python
from sklearn.preprocessing import StandardScaler

# Estandarizar los datos
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)
```

7. **Entrenar el modelo**: Se entrena el modelo con el dataset de entrenamiento.

```python
from sklearn.ensemble import RandomForestClassifier

# Entrenar el modelo
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)
```

8. **Evaluar el modelo**: Se evalua el modelo con el dataset de prueba y se muestra la matriz de confusión y la precisión.

```python
from sklearn.metrics import confusion_matrix, accuracy_score

# Evaluar el modelo
# Predecir en el conjunto de prueba
y_pred = model.predict(X_test)

# Matriz de confusión
cm = confusion_matrix(y_test, y_pred)
print("Matriz de confusión:\n", cm)

# Precisión
accuracy = accuracy_score(y_test, y_pred)
print("Precisión:", accuracy)
```

9. **Visualizar resultados**

**a. Matriz de confusión** : Se visualiza la matriz de confusión para entender mejor el desempeño del modelo.

```python
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix

# Matriz de confusión
cm = confusion_matrix(y_test, y_pred)

# Visualizar la matriz de confusión
plt.figure(figsize=(8, 6)) #(6,4)
sns.heatmap(cm, annot=True, cmap="Blues", fmt="d")
plt.title("Matriz de Confusión - Random Forest")
plt.xlabel("Predicho")
plt.ylabel("Real")
plt.show()
```

**Interpretación de la matriz de confusión**
- Los valores en la diagonal principal representan las predicciones correctas.
- Los valores fuera de la diagonal principal representan las predicciones incorrectas.
- La precisión se calcula como la suma de las predicciones correctas dividida por el número total de predicciones.

**b. Importancia de Variables**:
Esto responde: ¿Qué variables son más importantes para predecir la variable objetivo? 

```python
import seaborn as sns
import matplotlib.pyplot as plt

# Obtener la importancia de las variables
feature_importances = pd.Series(
    model.feature_importances_, index=X.columns
).sort_values(ascending=False)

# Visualizar la importancia de las variables
plt.figure(figsize=(10, 6))
sns.barplot(x=feature_importances, y=feature_importances.index, palette="Blues")
plt.title("Importancia de Variables - Random Forest")
plt.xlabel("Importancia")
plt.ylabel("Variables")
plt.show()
```

**Interpretación de la importancia de variables**
- La importancia de las variables se calcula como la suma de las contribuciones de cada variable a todas las decisiones en el modelo.
- Las variables con mayor importancia son las más relevantes para predecir la variable objetivo.

**c. Visualizacion de Predicciones vs Valores Reales**
Se visualiza un diagrama de dispersión donde se compara los valores reales con las predicciones.

```python
import seaborn as sns
import matplotlib.pyplot as plt

# Visualizar las predicciones vs los valores reales
plt.figure(figsize=(10, 6))
sns.scatterplot(x=y_test, y=y_pred)
plt.title("Predicciones vs Valores Reales - Random Forest")
plt.xlabel("Valores Reales")
plt.ylabel("Predicciones")
plt.show()
```

**Interpretación de la visualización**
- Los puntos cercanos a la línea diagonal indican que el modelo predice valores cercanos a los reales.
- La dispersión de los puntos alrededor de la línea diagonal indica la precisión del modelo.

**d. Curva ROC y AUC**
Esto responde: ¿Qué tan bueno es el modelo para distinguir entre las dos clases?
Esto es clave en IA moderna, porque permite evaluar el desempeño del modelo en diferentes umbrales de clasificación.

```python
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.metrics import roc_curve, roc_auc_score

# Calcular la curva ROC y el AUC
fpr, tpr, _ = roc_curve(y_test, y_pred)
roc_auc = roc_auc_score(y_test, y_pred)

# Visualizar la curva ROC
plt.figure(figsize=(10, 6))
sns.lineplot(x=fpr, y=tpr)
plt.plot([0, 1], [0, 1], linestyle="--")
plt.title("Curva ROC - Random Forest")
plt.xlabel("Tasa de Falsos Positivos")
plt.ylabel("Tasa de Verdaderos Positivos")
plt.show()
```

**Interpretación de la curva ROC y AUC**
- Los valores cercanos a 1 indican que el modelo es capaz de distinguir entre las dos clases. (Excelente)
- Los valores cercanos a 0.5 indican que el modelo no es capaz de distinguir entre las dos clases. (Random guessing)
- Los valores cercanos a 0 indican que el modelo es capaz de distinguir entre las dos clases, pero de manera inversa. (Muy Malo)

---
## Parte 2: Regresión (Dataset Boston)
**Problema**: Predecir el precio de las casas.
**Descargar Dataset**: [Boston](https://www.kaggle.com/datasets/altruistdev/boston-housing-dataset)

## Actividad 1
1. **Cambia el modelo a:** 
    * **LogisticRegression**
    * **KNN** 
2. **¿Cuál tiene mejor desempeño?** 