# Changelog

Todos los cambios relevantes de este proyecto se documentan aquí.
Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/)
y versionado [SemVer](https://semver.org/lang/es/).

## [1.0.0] - 2026-12-05

### Añadido

- Ingesta reproducible del corte 2022-1 de Saber 11 desde datos.gov.co.
- Pipeline DVC con etapas `ingest`, `prepare`, `train` y `evaluate`.
- Variables derivadas de estrato, educación de los padres, tamaño del hogar y
  acceso a computador e internet.
- Clasificador `HistGradientBoostingClassifier` con umbral de 300 puntos.
- API FastAPI con `/health`, `/model`, `/predict` y demo HTML en `/`.
- Contrato Pydantic con validación de campos faltantes y extraños.
- Pruebas de features, target, API y metadatos.
- `Dockerfile` multi-etapa, usuario no root y `HEALTHCHECK`.
- `compose.yaml` para ejecución local y `render.yaml` para despliegue.
- Documentación de datos, arquitectura, despliegue y SDD.
- Artefactos de especificación en `specs/`.

### Notas

- El modelo y las métricas se versionan en Git para simplificar el despliegue
  del taller.
- El conjunto de datos no se versiona; se reconstruye con `uv run dvc repro`.
