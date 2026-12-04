# Tareas: servicio Saber 11

**Feature:** `001-prediccion-saber11`

Leyenda: `[P]` paralelizable · `[US1]` historia de usuario · evidencia entre
paréntesis.

## Fase 1 · Bootstrap

- [x] T001 Crear estructura con Cookiecutter Data Science. (`tree`)
- [x] T002 Configurar `pyproject.toml`, `uv.lock` y `.python-version`. (`uv sync`)
- [x] T003 Inicializar DVC y definir `params.yaml`. (`dvc init`)
- [x] T004 Inicializar Spec Kit y escribir la constitución. (`specs/constitution.md`)

## Fase 2 · Datos (US3)

- [x] T005 [P] Implementar consulta SoQL y validación en `dataset.py`. (`dvc repro` ingest)
- [x] T006 [P] Implementar limpieza y variables derivadas en `features.py`.
- [x] T007 Definir target `punt_global >= 300` y split estratificado. (`metrics.json`)
- [x] T008 Generar figura de distribución sin dependencias extra. (`reports/figures/*.svg`)
- [x] T009 Excluir puntajes por área para evitar fuga. (`FEATURE_COLUMNS`)

## Fase 3 · Modelo (US3)

- [x] T010 Construir `Pipeline` con OneHot + imputación + HGB. (`train.py`)
- [x] T011 Persistir artefacto con features, versión y umbral. (`models/model.joblib`)
- [x] T012 Calcular ROC-AUC, accuracy, F1, Brier y matriz de confusión. (`metrics.json`)
- [x] T013 Documentar decisión de umbral y limitaciones. (`data_dictionary.md`)

## Fase 4 · API (US1, US2)

- [x] T014 Definir `StudentProfile` y `PredictionResponse` estrictos. (`schemas.py`)
- [x] T015 Cargar el modelo en el lifespan y fallar temprano. (`main.py`)
- [x] T016 Implementar `/health`, `/model` y `/predict`. (`pytest`)
- [x] T017 Servir demo HTML en `/`. (`GET /`)
- [x] T018 Probar 200, 422 por campos faltantes y 422 por campos extra. (`pytest`)

## Fase 5 · Contenedor (US4)

- [x] T019 Escribir Dockerfile multi-stage con uv. (`docker build`)
- [x] T020 Crear usuario no root y healthcheck. (`docker inspect`)
- [x] T021 Definir `compose.yaml` con puerto 8000. (`docker compose up`)
- [x] T022 Verificar `/health` local. (`curl -i`)

## Fase 6 · Exposición (US4)

- [x] T023 Versionar modelo y métricas para el build. (`git ls-files`)
- [x] T024 Levantar con `docker compose up --build` dentro de WSL. (`docker compose ps`)
- [x] T025 Comprobar `HTTP 200` en `localhost:8000/health`. (`curl -i`)
- [x] T026 Verificar la demo HTML y Swagger. (`http://localhost:8000`)
- [x] T027 Documentar diagnóstico y plan B. (`deployment.md`)
- [ ] T028 (Extensión) Desplegar en Render con `render.yaml`.

## Fase 7 · Cierre

- [x] T029 Escribir README, CHANGELOG y docs. (`README.md`)
- [x] T030 Ejecutar lint, pruebas y reproducibilidad final. (`ruff`, `pytest`, `dvc repro`)
- [x] T031 Revisar ética y disclaimer. (`main.py`)
- [x] T032 Preparar demo de 3 minutos. (`presentacion`)

## Extensiones para quien avance rápido

- [ ] E033 Añadir `pytest-cov` y publicar cobertura.
- [ ] E034 Añadir un endpoint `/predict/batch`.
- [ ] E035 Registrar el modelo en MLflow o DVC Studio.
- [ ] E036 Añadir monitoreo de latencia con middleware.
- [ ] E037 Probar calibración (`CalibratedClassifierCV`).
