# Plan técnico: servicio Saber 11

**Feature:** `001-prediccion-saber11` · **Entrada:** `spec.md`

## Resumen

Pipeline tabular clásico con scikit-learn, API FastAPI y despliegue Docker. La
prioridad es la reproducibilidad y el contrato, no la complejidad del modelo.

## Contexto técnico

| Aspecto | Decisión |
|---|---|
| Lenguaje | Python 3.12 |
| Dependencias | `uv` + `uv.lock` |
| Estructura | Cookiecutter Data Science v2 adaptada a `src/` |
| Pipeline | DVC 3.x, cuatro etapas |
| Datos | CSV crudo + Parquet procesado |
| Modelo | `HistGradientBoostingClassifier` |
| Preprocesamiento | `OneHotEncoder` + `SimpleImputer` en `ColumnTransformer` |
| Serialización | `joblib` del `Pipeline` completo |
| API | FastAPI + uvicorn + Pydantic v2 |
| Pruebas | pytest + `httpx` TestClient |
| Contenedor | Docker multi-stage con `uv` |
| Deploy | Docker Compose en WSL (Render opcional) |

## Constitución

| Principio | Cómo se cumple |
|---|---|
| Reproducibilidad | `uv.lock`, `dvc.lock`, parámetros en YAML |
| Spec primero | `spec.md` referencia cada requisito |
| Contrato probado | Tests de `/health`, `/model`, `/predict` |
| Operable | `/health`, fail-fast, non-root, healthcheck |
| Ética | Disclaimer, sin scores de área, docs de sesgo |

## Estructura

```text
src/saber11_ml_service/
├── api/          # main, model, schemas, static
├── modeling/     # train, evaluate
├── config.py
├── dataset.py
├── features.py
└── plots.py
tests/            # API + features + target
specs/            # SDD
```

## Fases

### Fase 0 · Bootstrap (15 min)

- `ccds` para la estructura.
- `uv init` / `uv add` y `uv.lock`.
- `dvc init`, `params.yaml`, `dvc.yaml`.
- `specify init --here` y constitución.

### Fase 1 · Datos (20 min)

- Consulta SoQL con corte fijo y orden estable.
- Validación de columnas y volumen.
- Split estratificado 80/20.
- Variables derivadas y target.

### Fase 2 · Modelo (25 min)

- Pipeline único de preprocesamiento + clasificador.
- Entrenamiento rápido (< 1 min).
- Métricas y artefacto con metadatos.

### Fase 3 · API (20 min)

- Contratos Pydantic estrictos.
- Carga del artefacto en el lifespan.
- `/health`, `/model`, `/predict`.
- Demo HTML y pruebas.

### Fase 4 · Contenedor (15 min)

- Builder con uv y runtime slim.
- Usuario no root y healthcheck.
- Compose con puerto 8000.

### Fase 5 · Exposición (15 min)

- `docker compose up --build` dentro de WSL.
- Smoke test con `curl -i http://localhost:8000/health`.
- (Extensión) Blueprint de Render con `render.yaml`.

### Fase 6 · Cierre (10 min)

- README, CHANGELOG y evidencia.
- Una mejora incremental (umbral, mensaje de error o métrica).

## Restricciones y mitigaciones

- **Red:** reintentos en ingest; token opcional.
- **Docker ausente:** uvicorn + cloudflared.
- **Tiempo:** repo de referencia y checkpoints.
- **Modelo grande:** HGB y 12 features mantienen el artefacto en ~240 KB.

## Puertas de calidad

1. `uv run dvc repro` sin errores.
2. `uv run pytest` verde.
3. `uv run ruff check .` limpio.
4. `docker compose up --build` + `/health` 200.
5. `HTTP 200` en `localhost:8000/health` desde WSL.

## Riesgos residuales

- El corte no es representativo del país.
- El plan free de Render (extensión) tiene cold starts.
- El modelo puede reproducir sesgos socioeconómicos.
