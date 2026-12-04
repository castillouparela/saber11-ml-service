# Quickstart · 10 comandos

Requisitos: Git, `uv`, WSL2 con Ubuntu y Docker (Docker Desktop con integración
WSL o Docker Engine dentro de Ubuntu).

Desde **Ubuntu (WSL)**:

```bash
# 0. Proyecto
cd /mnt/c/Users/casti/Documentos/workshop-estudia-2026/saber11-ml-service

# 1. Estructura (si empiezas de cero; responde las preguntas de ccds)
# uvx --from cookiecutter-data-science ccds
# cd saber11-ml-service

# 2. Dependencias
uv sync

# 3. Spec-Driven Development
uv tool install specify-cli
specify init --here --force --integration opencode \
  --integration-options="--configure-ignore-file"

# 4. DVC
uv run dvc init
uv run dvc repro

# 5. Pipeline reproducible
uv run dvc repro

# 6. API local
uv run uvicorn saber11_ml_service.api.main:app --reload --port 8000

# 7. Verificación
curl -i http://localhost:8000/health
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d @tests/payload.json

# 8. Pruebas
uv run pytest

# 9. Contenedor en WSL
docker compose up --build

# 10. Evidencia HTTP 200
curl -i http://localhost:8000/health
```

Al final: `HTTP/1.1 200 OK` con `model_loaded: true`. La nube (Render) es una
extensión opcional, no un requisito.
