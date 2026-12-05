# SDD con Spec Kit

Este proyecto se construyó con **Spec-Driven Development (SDD)**: primero la
especificación, luego el plan, luego las tareas y al final el código. La IA
genera borradores; el equipo revisa y decide.

## Instalación

```bash
uv tool install specify-cli
specify --version
```

## Punto de partida del taller

Los equipos parten de `starter/saber11-starter/`, que ya trae `.specify/` y
`.opencode/commands/` inicializados. **No** necesitan ejecutar `specify init` al
comenzar; solo lo usan si crean un proyecto desde cero (apéndice de la guía del
estudiante).

## Inicializar en un proyecto existente

Desde la raíz del repositorio (después de crear la estructura con Cookiecutter
Data Science):

```bash
specify init --here --force --script sh --integration opencode \
  --integration-options="--configure-ignore-file"
```

Esto crea `.specify/` y los comandos en `.opencode/commands/`. En OpenCode se
invocan con punto:

```text
/speckit.constitution
/speckit.specify
/speckit.clarify
/speckit.plan
/speckit.tasks
/speckit.analyze
/speckit.implement
/speckit.converge
/speckit.checklist
```

`/speckit.clarify` hace hasta 5 preguntas de aclaración y actualiza `spec.md`;
`/speckit.analyze` es solo lectura y compara `spec.md`, `plan.md` y `tasks.md`;
`/speckit.checklist` genera checklists opcionales de calidad de requisitos (no
son pruebas de implementación).

> `--configure-ignore-file` añade `.specify/` al `.ignore` para que OpenCode
> pueda leer la constitución y las plantillas.

## Flujo usado en el taller

### 1. Constitución (una vez)

```text
/speckit.constitution Prioriza reproducibilidad (uv + DVC), un contrato HTTP
estable, pruebas automatizadas y uso ético de datos educativos. Nada se
considera terminado si no hay evidencia de un HTTP 200 y una métrica.
```

### 2. Especificación (el qué y el porqué)

```text
/speckit.specify Construye un servicio que estime la probabilidad de que un
estudiante alcance 300+ puntos en Saber 11 usando su contexto académico y
socioeconómico. Debe exponer /health, /model y /predict, validar la entrada,
responder en menos de 1 segundo y ejecutarse con Docker Compose en WSL.
No debe usar puntajes por área como entrada. Incluye un disclaimer ético.
```

Revisa `specs/001-prediccion-saber11/spec.md`: historias, requisitos,
criterios de aceptación y no-objetivos.

### 3. Plan (el cómo técnico)

```text
/speckit.plan Usa Python 3.12 con uv, Cookiecutter Data Science, DVC para el
pipeline, scikit-learn (HistGradientBoosting), FastAPI y Docker Compose en WSL.
Guarda el Pipeline completo en models/model.joblib. Pruebas con pytest.
```

### 4. Tareas

```text
/speckit.tasks
```

Genera `tasks.md` ordenado por dependencias. En el taller se marca una tarea
solo cuando hay evidencia (comando ejecutado, test verde o URL).

### 5. Implementación y convergencia

```text
/speckit.implement
/speckit.converge
```

Implementa por fases, revisa el diff y vuelve a converger hasta que no haya
brechas entre especificación, plan y código.

## Artefactos del repositorio

| Archivo | Contenido |
|---|---|
| `.specify/memory/constitution.md` | Constitución que lee el agente |
| `specs/constitution.md` | Copia legible de la constitución del equipo |
| `specs/001-prediccion-saber11/spec.md` | Qué se construye y criterios de aceptación |
| `specs/001-prediccion-saber11/plan.md` | Stack, fases y restricciones |
| `specs/001-prediccion-saber11/tasks.md` | Tareas verificables |
| `specs/001-prediccion-saber11/research.md` | Decisiones y alternativas |
| `specs/001-prediccion-saber11/data-model.md` | Entidades y contrato de datos |
| `specs/001-prediccion-saber11/contracts/openapi.yaml` | Contrato HTTP |
| `specs/001-prediccion-saber11/quickstart.md` | Camino corto de 10 comandos |

> En el starter, estos artefactos **no existen todavía**: los genera el equipo
> con `/speckit.*`. La carpeta de referencia los incluye como ejemplo ya
> resuelto.

## Reglas de uso en el taller

1. **Una idea por prompt.** No pidas “haz todo el proyecto”.
2. **Revisa antes de aceptar.** La IA puede inventar rutas o dependencias.
3. **Evidencia sobre opinión.** Un check se marca con un comando o una URL.
4. **No pegues secretos** en prompts ni en `.specify/`.
5. **Si algo no cuadra, vuelve a la spec**, no parches el código a ciegas.
