# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC # basic_statistics — Estadística descriptiva con Plotly
# MAGIC
# MAGIC **Curso:** TI2006B · MLOps in Databricks (Actividad 4.2)
# MAGIC **Alumno:** Jorge López Martínez · A01385731
# MAGIC **Rama:** `students/A01385731/stats`
# MAGIC
# MAGIC ## Pregunta
# MAGIC ¿Cómo varían los montos de las transacciones entre canales (Online vs. Store)?
# MAGIC
# MAGIC ## Fuente de datos
# MAGIC Datos **sintéticos** generados dentro del notebook con `numpy.random.default_rng(42)`
# MAGIC (distribución lognormal, μ = 3.5, σ = 0.6). 200 filas: 100 *Online* y 100 *Store*.
# MAGIC No se usan datos privados ni credenciales, por lo que el notebook puede vivir en GitHub.
# MAGIC Ambos canales salen de la **misma distribución**: cualquier diferencia observada es ruido
# MAGIC de muestreo, no un efecto real del canal.
# MAGIC
# MAGIC ## Unidades
# MAGIC `amount` está en *unidades sintéticas* (no es una moneda real). `channel` es categórica.
# MAGIC
# MAGIC ## Política de valores faltantes
# MAGIC Se inyecta a propósito un `NaN` en la fila 0 (`amount`). Las filas con `amount` o `channel`
# MAGIC faltante se **excluyen** (no se imputan). Se esperan 200 filas crudas, 1 faltante y 199 analizadas.
# MAGIC No se aplica ningún otro filtro ni muestreo.

# COMMAND ----------

# MAGIC %md
# MAGIC ## 1. Dependencias
# MAGIC pandas y NumPy vienen en el cómputo serverless de Databricks; Plotly **no** (primer intento: `ModuleNotFoundError: No module named 'plotly'`). Se instala con versión fija a nivel notebook; la misma celda corre dentro del Job.

# COMMAND ----------

# MAGIC %pip install -q plotly==6.0.1

# COMMAND ----------

# MAGIC %md
# MAGIC ## 2. Generar los datos y revisar faltantes

# COMMAND ----------

import numpy as np
import pandas as pd
import plotly
import plotly.express as px

SEED = 42
rng = np.random.default_rng(SEED)
df = pd.DataFrame({
    "channel": ["Online"] * 100 + ["Store"] * 100,
    "amount": np.round(rng.lognormal(3.5, 0.6, 200), 2),
})
df.loc[0, "amount"] = np.nan  # faltante intencional para probar la política

print("Versions (numpy, pandas, plotly):", np.__version__, pd.__version__, plotly.__version__)
print("Rows:", len(df))
print("Missing values:\n", df[["amount", "channel"]].isna().sum())

# COMMAND ----------

# MAGIC %md
# MAGIC ## 3. Limpieza y validaciones

# COMMAND ----------

clean = df.dropna(subset=["amount", "channel"]).copy()
if len(clean) < 2 or not np.isfinite(clean["amount"]).all():
    raise ValueError("Need at least two finite amounts")

excluded = len(df) - len(clean)
print("Analyzed rows:", len(clean), "| Excluded rows:", excluded)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 4. Estadística descriptiva
# MAGIC `describe()` reporta conteo, media, desviación estándar **muestral** (ddof = 1), mínimo, cuartiles y máximo.

# COMMAND ----------

print(clean["amount"].describe().round(2))
print("Median:", round(clean["amount"].median(), 2))
print("Skewness:", round(clean["amount"].skew(), 2))

# COMMAND ----------

by_channel = clean.groupby("channel")["amount"].agg(
    ["count", "mean", "median", "std", "min", "max"]
).round(2)
print(by_channel)

# Reconciliación: los conteos por grupo deben sumar las filas analizadas
assert by_channel["count"].sum() == len(clean), "Group counts do not match analyzed rows"
print("Group counts sum:", by_channel["count"].sum(), "== analyzed rows:", len(clean))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 5. Gráficas interactivas (Plotly)
# MAGIC Ambas gráficas usan exactamente las mismas filas limpias (`clean`) que las estadísticas.

# COMMAND ----------

histogram = px.histogram(
    clean, x="amount", nbins=20, title="Transaction amount distribution",
    labels={"amount": "Amount (synthetic units)"},
)
histogram.update_yaxes(title_text="Number of transactions")
histogram.show()

# COMMAND ----------

box = px.box(
    clean, x="channel", y="amount", title="Amounts by channel",
    labels={"amount": "Amount (synthetic units)", "channel": "Channel"},
)
box.show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## 6. Interpretación y conclusiones
# MAGIC
# MAGIC **Resultados (seed 42):** 200 filas crudas, 1 monto faltante, 199 analizadas (Online 99 + Store 100 = 199).
# MAGIC Media 37.61, mediana 32.06, desviación estándar muestral 23.12, mínimo 9.21, Q1 22.31, Q3 45.72, máximo 190.25.
# MAGIC
# MAGIC - **Observación con estadísticas:** la media (37.61) es mayor que la mediana (32.06) y la asimetría es positiva (≈ 2.4).
# MAGIC   Unos pocos montos altos jalan la media hacia arriba; la mediana describe mejor el monto "típico".
# MAGIC - **Observación con gráficas:** el histograma tiene cola larga a la derecha. En el box plot las medianas de
# MAGIC   Online (32.78) y Store (30.64) son muy parecidas y las cajas (IQR) casi se traslapan; Store muestra más
# MAGIC   puntos atípicos arriba del bigote y la dispersión más alta (std 27.84 vs 17.01), sobre todo por un valor de 190.25.
# MAGIC - **Grupos desiguales:** Online tiene 99 filas y Store 100 por el faltante excluido; el efecto es mínimo.
# MAGIC - **Conclusión:** no hay evidencia de que el canal cambie el monto. Es lo esperado, porque ambos
# MAGIC   canales vienen de la misma distribución; la diferencia de medias (35.65 vs 39.55) viene de valores extremos.
# MAGIC - **Limitación:** datos sintéticos y muestra pequeña (≈100 por canal); no se hizo prueba de hipótesis,
# MAGIC   y excluir una fila de Online podría sesgar levemente ese grupo.
# MAGIC
# MAGIC *Editado desde GitHub (rama students/A01385731/stats) y verificado con pull en Databricks.*
# MAGIC
