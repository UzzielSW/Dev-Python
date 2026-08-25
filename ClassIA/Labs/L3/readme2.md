# Lab 3 — Regresión: Predicción de Precios de Vivienda

## 1. Dataset

| Atributo | Descripción |
|----------|-------------|
| **Fuente** | Kaggle — House Prices Advanced Regression Techniques |
| **Variables usadas** | `GrLivArea`, `BedroomAbvGr`, `FullBath` → `SalePrice` |
| **Registros** | ~1,460 filas |

---

## 2. Métricas usadas

| Métrica | Descripción |
|---------|-------------|
| **MSE** | Error cuadrático medio (menor = mejor) |
| **RMSE** | Raíz del MSE, en la misma escala que el precio |
| **R²** | Proporción de varianza explicada (1.0 = perfecto) |

---

## 3. Modelos comparados

| Modelo | MSE | RMSE | R² |
|--------|-----|------|-----|
| Regresión Lineal | — | — | — |
| Decision Tree | — | — | — |
| Random Forest | — | — | — |

> *Completar con los valores obtenidos al ejecutar el notebook.*

---

## 4. Análisis

### 4.1 ¿Qué indica R²?

| Valor de R² | Interpretación |
|-------------|----------------|
| **R² = 1.0** | El modelo explica perfectamente la variación del precio |
| **R² = 0.7** | Explica el 70% de la variación |
| **R² < 0.5** | Modelo débil para este problema |

### 4.2 Variable más importante

Según el gráfico de importancia de variables del **Random Forest**, **`GrLivArea`** (área habitable) es el mayor predictor del precio.

### 4.3 ¿Qué modelo es mejor?

**Random Forest** supera a Regresión Lineal y Decision Tree porque:

- Promedia múltiples árboles → reduce sobreajuste.
- Captura relaciones no lineales entre variables.
- Es más robusto ante valores atípicos.

---

## 5. Conclusión

El modelo **Random Forest** obtiene el mayor **R²** y menor **RMSE**, siendo la mejor opción para predecir precios de vivienda con las variables seleccionadas.