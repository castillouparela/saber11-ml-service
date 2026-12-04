# Especificación: servicio de predicción Saber 11

**Feature:** `001-prediccion-saber11` · **Estado:** implementada · **Fecha:** 2026-12-05

## Contexto y problema

Un equipo tiene un notebook que entrena un modelo, pero nadie puede consumirlo:
no hay contrato, no es reproducible y no está disponible por HTTP. El reto es
convertirlo en un servicio real, desplegado y verificable, en menos de 3 horas.

## Historias de usuario

### US1 · Consumidor consulta una predicción (P1)

Como orientador educativo, quiero enviar el contexto de un estudiante y recibir
una probabilidad de alcanzar 300+ puntos, para explorar patrones de forma
agregada.

**Criterios de aceptación**

1. `POST /predict` acepta un JSON con 12 campos y responde `200`.
2. La respuesta incluye `probability`, `label`, `model_version` y `disclaimer`.
3. Si falta un campo o llega uno extra, responde `422` con detalle.
4. La probabilidad está entre 0 y 1.

### US2 · Operador verifica el servicio (P1)

Como responsable del despliegue, quiero un endpoint de salud y metadatos para
saber si el modelo cargó y qué versión está activa.

**Criterios de aceptación**

1. `GET /health` responde `200` con `status: "ok"` y `model_loaded: true`.
2. `GET /model` devuelve versión, fecha de entrenamiento, features y métricas.
3. Si el artefacto no existe, el arranque falla con un mensaje accionable.

### US3 · Equipo reproduce el resultado (P2)

Como integrante del equipo, quiero ejecutar un solo comando para descargar datos,
entrenar y evaluar, para obtener el mismo modelo y las mismas métricas.

**Criterios de aceptación**

1. `uv sync` instala todo desde cero.
2. `uv run dvc repro` ejecuta `ingest → prepare → train → evaluate`.
3. `reports/metrics.json` incluye ROC-AUC, accuracy, F1 y matriz de confusión.
4. `uv run pytest` pasa sin depender de un modelo previamente entrenado.

### US4 · Servicio expuesto desde WSL (P1)

Como facilitador, quiero levantar el API con Docker Compose dentro de WSL y
obtener un `HTTP 200` en `http://localhost:8000/health`, para demostrar el paso
de notebook a servicio real sin depender de la nube.

**Criterios de aceptación**

1. `docker compose up --build` sirve la API en `localhost:8000` desde WSL.
2. La imagen se construye sin secretos y corre como usuario no root.
3. `GET /health` devuelve `200` con `model_loaded: true`.
4. La demo HTML permite obtener una predicción sin usar `curl`.
5. (Extensión opcional) El mismo contenedor se despliega en Render y responde
   `200` en una URL pública.

## Requisitos funcionales

| ID | Requisito |
|---|---|
| FR-001 | Ingestar el corte 20221 de Saber 11 desde datos.gov.co |
| FR-002 | Derivar `alto_desempeno = punt_global >= 300` |
| FR-003 | Excluir puntajes por área del conjunto de features |
| FR-004 | Entrenar un pipeline de clasificación y persistirlo |
| FR-005 | Calcular y publicar métricas de prueba |
| FR-006 | Exponer `/health`, `/model`, `/predict` y `/` |
| FR-007 | Validar estrictamente el esquema de entrada |
| FR-008 | Incluir disclaimer ético en cada predicción |
| FR-009 | Proveer Dockerfile, compose y blueprint opcional de Render |
| FR-010 | Documentar datos, arquitectura, despliegue y SDD |

## Requisitos no funcionales

| ID | Requisito |
|---|---|
| NFR-001 | Inferencia < 1 s en CPU para una fila |
| NFR-002 | Imagen Docker < 400 MB |
| NFR-003 | Arranque < 10 s con modelo local |
| NFR-004 | Código formateado y lint limpio (`ruff`) |
| NFR-005 | Cobertura de pruebas de los endpoints principales |

## Entidades

- **StudentProfile:** 12 campos categóricos/binarios del contexto.
- **Prediction:** probabilidad, etiqueta, umbral, versión y disclaimer.
- **ModelArtifact:** pipeline, features, versión, fecha, umbral de score.

## Fuera de alcance

- Autenticación, cuotas y multi-tenant.
- Reentrenamiento automático o monitoreo de deriva.
- Explicabilidad por instancia (SHAP).
- Persistencia de predicciones o datos personales.
- Uso del resultado para decisiones individuales.

## Criterios de éxito

| ID | Criterio |
|---|---|
| SC-001 | Un equipo obtiene `HTTP 200` en `localhost:8000` en 180 minutos |
| SC-002 | ROC-AUC ≥ 0.70 y accuracy > línea base |
| SC-003 | `uv run dvc repro` termina en < 5 min en un portátil |
| SC-004 | `uv run pytest` pasa en < 30 s |
| SC-005 | El README permite a otra persona reproducir el flujo sin ayuda |

## Supuestos

- Hay conexión a internet para descargar datos y construir la imagen.
- Docker Desktop/WSL2 está operativo.
- Docker Desktop con integración WSL2 (Ubuntu) o Docker Engine dentro de WSL.
- Cada pareja tiene una cuenta de GitHub para versionar el proyecto.
- El modelo es una demostración educativa, no un producto de admisiones.

## Riesgos

| Riesgo | Mitigación |
|---|---|
| Socrata lento o caído | Reintentos y token opcional; datos crudos se cachean en DVC |
| Docker no disponible | Ejecución local con uvicorn y túnel cloudflared |
| Docker o WSL no disponible | Verificar integración; plan B con `uv run uvicorn` y túnel |
| Tiempo insuficiente | Repo de referencia y checkpoints cada 15 min |
| Sesgo del dataset | Disclaimer, análisis ético y prohibición de uso individual |
