# Evidencias de validación

Registro de la corrida de referencia del proyecto. Sirve como línea base para el
facilitador: si tu salida difiere mucho, revisa la versión de datos o el entorno.

**Fecha:** 2026-12-04 · **Entorno:** Windows 11 + WSL2 (Ubuntu), Docker Engine
29.2.1, Python 3.12.12, uv 0.10.4.

## 1. Pipeline reproducible

```text
$ uv run dvc repro
Running stage 'ingest':
OK ingest: 20,049 filas -> data/raw/saber11_20221.csv
Running stage 'prepare':
OK prepare: train=16,039 test=4,010 positivos_train=45.1%
Running stage 'train':
OK train: 16,039 filas -> models/model.joblib (240 KB)
Running stage 'evaluate':
OK evaluate: ROC-AUC=0.8676 accuracy=0.7815
```

## 2. Métricas (`reports/metrics.json`)

| Métrica | Valor |
|---|---:|
| ROC-AUC | 0,8676 |
| Accuracy | 0,7815 |
| Precisión | 0,7448 |
| Recall | 0,7851 |
| F1 | 0,7644 |
| Brier | 0,1464 |
| Línea base | 0,5486 |

Matriz de confusión: TN=1713 · FP=487 · FN=389 · TP=1421.

## 3. Pruebas y lint

```text
$ uv run pytest
11 passed, 1 warning in 1.20s

$ uv run ruff check .
All checks passed!
```

## 4. Imagen Docker

```text
$ docker build -t saber11-ml-service:1.0.0 .
...
$ docker image inspect saber11-ml-service:1.0.0 --format='{{.Size}}'
364904697
```

≈ 348 MiB. La mayor parte son `scikit-learn`, `pandas`, `pyarrow` y `scipy`.

## 5. Contenedor y endpoints

```text
$ docker compose up --build -d
$ docker compose ps
NAME          IMAGE                      STATUS
saber11-api   saber11-ml-service:1.0.0   Up (healthy)

$ docker inspect --format='{{.State.Health.Status}}' saber11-api
healthy
```

| Endpoint | Método | Código |
|---|---|---:|
| `/health` | GET | 200 |
| `/model` | GET | 200 |
| `/` | GET | 200 |
| `/docs` | GET | 200 |
| `/predict` (payload válido) | POST | 200 |
| `/predict` (payload incompleto) | POST | 422 |

Respuesta real de `/health`:

```json
{"status":"ok","model_loaded":true,"model_version":"1.0.0","uptime_seconds":22.69}
```

Respuesta real de `/predict` con `tests/payload.json`:

```json
{
  "prediction": 0,
  "label": "no_alto",
  "probability": 0.076,
  "decision_threshold": 0.5,
  "score_reference": 300.0,
  "model_version": "1.0.0",
  "disclaimer": "Estimación estadística con fines educativos. No debe usarse para aceptar, rechazar o etiquetar a una persona."
}
```

## 6. Presentación

El deck `presentacion/De_Unnamed_ipynb_a_Status_200.pptx` se exportó a PNG con
PowerPoint y se revisaron las 20 diapositivas. No hay texto desbordado ni
solapamientos en la revisión visual.

## Cómo reproducir esta evidencia

```bash
cd saber11-ml-service
uv sync
uv run dvc repro
uv run pytest
uv run ruff check .
docker compose up --build -d
docker compose ps
curl -i http://localhost:8000/health
curl -i -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" -d @tests/payload.json
docker compose down
```
