# Saber 11 ML Service

[![Python 3.12](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/)
[![uv](https://img.shields.io/badge/deps-uv-261230.svg)](https://docs.astral.sh/uv/)
[![DVC](https://img.shields.io/badge/pipeline-DVC-13ADC7.svg)](https://dvc.org/)
[![FastAPI](https://img.shields.io/badge/API-FastAPI-009688.svg)](https://fastapi.tiangolo.com/)

Solución de referencia del taller **De Unnamed.ipynb a Status 200**. Convierte un
modelo de clasificación entrenado con datos abiertos en un servicio HTTP listo
para consumir, reproducible y desplegable con Docker.

> **Si eres estudiante:** este repo es la solución, no el punto de partida.
> Empieza en [`../starter/saber11-starter/`](../starter/saber11-starter/) y usa
> esta carpeta solo como plan B o para comparar al final.

> **Uso responsable:** el modelo estima una probabilidad agregada con fines
> educativos. No debe usarse para aceptar, rechazar o etiquetar estudiantes.

## ¿Qué predice?

Dado el contexto académico y socioeconómico de un estudiante, estima la
probabilidad de alcanzar **300 o más puntos** en la prueba Saber 11.

- **Fuente:** [Resultados únicos Saber 11](https://www.datos.gov.co/d/kgxf-xxbe),
  ICFES, datos.gov.co.
- **Corte:** periodo `20221` (20.049 registros).
- **Objetivo:** `alto_desempeno = punt_global >= 300`.
- **Variables:** área, calendario, carácter, jornada y naturaleza del colegio;
  género; educación de madre y padre; estrato; personas en el hogar; tenencia de
  computador e internet.
- **Modelo:** `HistGradientBoostingClassifier` + `OneHotEncoder` dentro de un
  `Pipeline` de scikit-learn.

## Arquitectura

```text
datos.gov.co (API Socrata)
        │  dvc repro
        ▼
data/raw ──► data/processed ──► models/model.joblib
                                      │
                                      ▼
                              FastAPI (uvicorn)
                                      │
                                      ▼
                         Docker Compose en WSL
                                      │
                                      ▼
                    localhost:8000/health (HTTP 200)
```

El pipeline tiene cuatro etapas: `ingest` → `prepare` → `train` → `evaluate`.
DVC guarda hashes de datos, código, parámetros y artefactos para que el
resultado sea reproducible.

## Requisitos

- Python 3.12 (lo instala `uv` si hace falta)
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- Git
- WSL2 con Ubuntu y Docker (Docker Desktop con integración WSL, o Docker Engine
  dentro de Ubuntu). Es el camino oficial de exposición del API.

## Inicio rápido

Desde **Ubuntu (WSL)**, en la carpeta del proyecto:

```bash
# 0. Ubicarse (ajusta la ruta si tu usuario cambia)
cd /mnt/c/Users/casti/Documentos/workshop-estudia-2026/saber11-ml-service

# 1. Dependencias (crea .venv y uv.lock)
uv sync

# 2. Pipeline completo: descarga, limpia, entrena y evalúa
uv run dvc repro

# 3. Mira las métricas
cat reports/metrics.json

# 4. Levanta la API en local
uv run uvicorn saber11_ml_service.api.main:app --reload --port 8000
```

Abre <http://localhost:8000> para la demo, <http://localhost:8000/docs> para
Swagger y <http://localhost:8000/health> para el chequeo de salud.

### Probar la predicción

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d @tests/payload.json
```

Respuesta esperada (valores ilustrativos):

```json
{
  "prediction": 0,
  "label": "no_alto",
  "probability": 0.076,
  "decision_threshold": 0.5,
  "score_reference": 300.0,
  "model_version": "1.0.0",
  "disclaimer": "Estimación estadística con fines educativos..."
}
```

### Docker en WSL

```bash
# El modelo debe existir: primero `uv run dvc repro`
docker compose up --build

# En otra terminal WSL
curl -i http://localhost:8000/health
```

El `Dockerfile` usa una etapa de build con `uv` y una etapa de runtime sin
herramientas de desarrollo. El contenedor corre como usuario no root y trae
`HEALTHCHECK`.

## Exposición del API (WSL)

El entregable del taller es un `HTTP 200` en `http://localhost:8000/health`
desde WSL. La guía completa está en [docs/deployment.md](docs/deployment.md).

```bash
docker compose up --build
curl -i http://localhost:8000/health
curl -i -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d @tests/payload.json
```

Abre <http://localhost:8000> en Windows: WSL2 reenvía el puerto
automáticamente. Si no responde, revisa la integración WSL de Docker Desktop.

### Extensión opcional: Render

El repositorio incluye `render.yaml` por si el equipo quiere una URL pública.
No es requisito del taller. El plan gratuito se suspende por inactividad; la
primera petición puede tardar ~50 segundos.

## Estructura

```text
.
├── data/                  # raw, interim, processed (generados por DVC)
├── docs/                  # arquitectura, datos, despliegue y SDD
├── models/model.joblib    # artefacto entrenado
├── notebooks/             # exploración
├── references/            # fuente y licencia de los datos
├── reports/               # métricas y figuras
├── specs/                 # artefactos de Spec-Driven Development
├── src/saber11_ml_service/
│   ├── api/               # FastAPI, contratos y demo HTML
│   ├── modeling/          # train.py, evaluate.py
│   ├── config.py          # rutas, features y settings
│   ├── dataset.py         # ingesta desde datos.gov.co
│   ├── features.py        # limpieza y variables derivadas
│   └── plots.py           # gráfico SVG sin dependencias extra
├── tests/                 # pruebas de features, API y contrato
├── Dockerfile
├── compose.yaml
├── dvc.yaml
├── params.yaml
└── render.yaml
```

## Comandos útiles

| Comando | Qué hace |
|---|---|
| `uv sync` | Instala dependencias y el paquete en modo editable |
| `uv run dvc repro` | Ejecuta el pipeline completo |
| `uv run dvc dag` | Dibuja el DAG de etapas |
| `uv run dvc status` | Muestra qué está desactualizado |
| `uv run pytest` | Pruebas |
| `uv run ruff check .` | Linter |
| `docker compose up --build` | Construye y levanta la API |
| `docker compose down` | Detiene el servicio |

## Decisiones de diseño

- **Pipeline completo serializado:** la API no reimplementa la limpieza; carga
  el mismo `Pipeline` que se entrenó.
- **Contrato explícito:** Pydantic rechaza campos faltantes o extraños. Un JSON
  inválido devuelve `422`, no un `500`.
- **Fallo temprano:** si falta el modelo, la API no arranca y explica cómo
  generarlo.
- **Trazabilidad:** `dvc.lock` fija la versión de datos, parámetros y código.
- **Modelo versionado en Git:** excepción deliberada para que el build de Docker
  copie el artefacto sin un remoto DVC. En producción se usaría un registro de
  modelos.

## Ética y limitaciones

- Los datos son públicos y anonimizados, pero describen contextos
  socioeconómicos. El modelo puede reproducir desigualdades históricas.
- Un `punt_global` alto no depende solo de las variables disponibles; el modelo
  es una aproximación, no una explicación causal.
- No uses la salida para decisiones sobre personas. Úsala para explorar
  patrones y priorizar apoyos a nivel agregado.
- El corte `20221` no representa necesariamente a todos los estudiantes del país.

## Solución de problemas

| Síntoma | Causa probable | Solución |
|---|---|---|
| `FileNotFoundError: models/model.joblib` | No se ejecutó el pipeline | `uv run dvc repro` |
| `dvc: command not found` | Dependencias no instaladas | `uv sync` |
| Descarga lenta o `429` | Límite de Socrata | Reintenta o define `SOCRATA_APP_TOKEN` |
| `port is already allocated` | Otro proceso usa 8000 | `docker compose down` o cambia el puerto |
| `docker: command not found` en WSL | Integración WSL desactivada | Docker Desktop → Resources → WSL Integration |
| `localhost:8000` no abre en Windows | Reenvío de puertos | Usa `127.0.0.1`, `hostname -I` o reinicia WSL |
| Render responde 502 al inicio (extensión) | Cold start del plan free | Espera ~50 s y reintenta |
| `ModuleNotFoundError` dentro de Docker | Lock desactualizado | `uv lock` y reconstruye |

## Documentación

- [Diccionario de datos](docs/data_dictionary.md)
- [Arquitectura](docs/architecture.md)
- [Despliegue](docs/deployment.md)
- [Evidencias de validación](docs/evidencias.md)
- [Flujo SDD con Spec Kit](docs/sdd.md)
- [Fuente de datos](references/fuente_datos.md)

## Licencia

MIT. Datos: ICFES / datos.gov.co, según sus términos de uso.
