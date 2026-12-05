# Constitución del proyecto

**Versión:** 1.0.0 · **Ratificada:** 2026-12-05 · **Ámbito:** Saber 11 ML Service

## Principios

### 1. Reproducibilidad antes que velocidad

Todo resultado debe poder reconstruirse con `uv sync && uv run dvc repro` desde
un clon limpio. Las dependencias se fijan con `uv.lock`; datos, parámetros y
artefactos se versionan con DVC. Un notebook que “funciona en mi máquina” no es
un entregable.

### 2. La especificación es la fuente de verdad

Ninguna funcionalidad se implementa sin un requisito verificable en `spec.md`.
Si el código y la especificación divergen, se corrige la especificación o el
código, nunca se ignora la brecha.

### 3. Contrato HTTP explícito y probado

La API valida la entrada, devuelve códigos HTTP correctos (`200`, `422`, `500`) y
tiene pruebas automatizadas para `/health`, `/model` y `/predict`. Un cambio de
contrato exige actualizar `contracts/openapi.yaml`.

### 4. Operable por defecto

El servicio arranca con un comando, falla temprano si falta el modelo, expone
`/health`, corre como usuario no root y se puede desplegar con Docker. La
observabilidad mínima no es opcional.

### 5. Ética y transparencia

Los datos educativos se usan de forma agregada y exploratoria. Cada respuesta
incluye un disclaimer; no se aceptan decisiones individuales automatizadas. Los
sesgos conocidos se documentan.

## Restricciones

- Python 3.12, `uv` como gestor, DVC para el pipeline.
- Sin fuga de información: los puntajes por área no son variables de entrada.
- Sin secretos en el repositorio.
- El artefacto debe pesar menos de 10 MB y la inferencia debe responder en menos
  de 1 segundo en el plan gratuito.

## Flujo de trabajo

`specify → plan → tasks → implement → converge`. Cada tarea se marca solo con
evidencia (test, comando o URL). Las revisiones priorizan claridad, pruebas y
reproducibilidad sobre cantidad de código.

## Gobernanza

Cambios a esta constitución requieren justificación escrita y actualización de
versión. El equipo del taller la revisa al cierre de cada iteración.
