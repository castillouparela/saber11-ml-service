# Investigación y decisiones

## D1 · Conjunto de datos

**Opciones:** Saber 11 (ICFES), calidad del aire, incidentes viales, nacimientos.

**Decisión:** Saber 11, corte 20221.

**Motivo:** tabla limpia, target numérico claro, 20.049 filas, variables
interpretables y descarga estable por API. Los conjuntos de movilidad y vivienda
de Medellín aparecen como no tabulares en el portal al momento del taller.

**Consecuencia:** el modelo predice contexto educativo, no causalidad. Requiere
disclaimer ético.

## D2 · Target

**Opciones:** regresión de `punt_global`; clasificación con umbral 300;
clasificación por cuartiles.

**Decisión:** clasificación binaria `punt_global >= 300`.

**Motivo:** una probabilidad es más fácil de comunicar y demostrar en HTTP; el
umbral divide el corte en 45/55, sin desbalance extremo.

## D3 · Modelo

**Opciones:** regresión logística, Random Forest, HistGradientBoosting.

**Decisión:** HistGradientBoosting dentro de un Pipeline.

**Motivo:** buen rendimiento tabular, entrenamiento en segundos, soporte nativo
de valores faltantes y artefacto pequeño. La regresión logística queda como
línea base conceptual.

## D4 · Preprocesamiento

**Decisión:** OneHotEncoder para categóricas + imputación por mediana para
ordinales; todo dentro del Pipeline serializado.

**Motivo:** elimina la divergencia entre entrenamiento e inferencia. La API solo
construye las variables derivadas y llama al Pipeline.

## D5 · Threshold de decisión

**Decisión:** 0.5 por defecto, configurable con `DECISION_THRESHOLD`.

**Motivo:** valor estándar y fácil de explicar. En un caso real se ajustaría
según el costo de falsos positivos y negativos.

## D6 · Empaquetado

**Opciones:** imagen única con venv; imagen con pip; imagen con uv.

**Decisión:** multi-stage con uv y runtime `python:3.12-slim`.

**Motivo:** build reproducible desde `uv.lock`, imagen final sin uv ni
herramientas de desarrollo, usuario no root.

## D7 · Despliegue

**Opciones:** Docker Compose en WSL, Render, Railway, Fly.io, túnel.

**Decisión:** Docker Compose dentro de WSL como camino obligatorio; Render como
extensión opcional y cloudflared como plan B.

**Motivo:** el aula ya cuenta con WSL2 y Docker; exponer en `localhost:8000`
elimina cuentas, tarjetas y cold starts del camino crítico. La nube queda como
reto adicional para quien termine antes.

## D8 · Versionado del modelo

**Decisión:** `models/model.joblib` y `reports/metrics.json` se versionan en Git
con `cache: false` en DVC.

**Motivo:** el build de Docker copia el artefacto directamente y no necesita un
remoto DVC ni credenciales. En producción se usaría un registro de modelos y el
build haría `dvc pull`.

## Riesgos abiertos

- Representatividad del corte 20221.
- Sesgo socioeconómico y territorial.
- Deriva si el portal actualiza el recurso.
- Cold start y límites del plan free.
