# Exposición del API con WSL + Docker

El camino obligatorio del taller es **WSL2 + Docker Compose**: la API se
construye y ejecuta dentro de Ubuntu y se consume desde el navegador de Windows
en `http://localhost:8000`. No necesitas cuenta en la nube para obtener tu
primer `HTTP 200`.

## 0. Verificar WSL y Docker

Abre una terminal **Ubuntu (WSL)** y ejecuta:

```bash
docker --version
docker compose version
```

Si Docker Desktop está instalado en Windows, activa
**Settings → Resources → WSL Integration → Ubuntu**. Si usas Docker Engine
dentro de WSL, asegúrate de que el daemon esté corriendo:

```bash
sudo service docker start
docker info
```

> Todos los comandos de esta guía se ejecutan dentro de WSL, no en PowerShell.

## 1. Ir al proyecto

El proyecto vive en el disco de Windows. Desde WSL se accede por `/mnt/c/...`:

```bash
cd /mnt/c/Users/casti/Documentos/workshop-estudia-2026/saber11-ml-service
```

Verifica que estás en el lugar correcto:

```bash
ls Dockerfile compose.yaml models/model.joblib
```

Si el modelo no existe, genéralo una vez (requiere `uv` dentro de WSL o en
Windows; el pipeline puede ejecutarse en cualquiera de los dos):

```bash
uv run dvc repro
```

## 2. Construir y levantar

```bash
docker compose up --build
```

La primera construcción tarda 2–4 minutos. Cuando veas algo como:

```text
saber11-api  | INFO:     Uvicorn running on http://0.0.0.0:8000
saber11-api  | INFO:     Application startup complete.
```

el servicio está listo.

## 3. Comprobar el HTTP 200

En otra terminal WSL:

```bash
curl -i http://localhost:8000/health
```

Respuesta esperada:

```http
HTTP/1.1 200 OK
content-type: application/json

{"status":"ok","model_loaded":true,"model_version":"1.0.0","uptime_seconds":1.6}
```

Prueba una predicción:

```bash
curl -i -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d @tests/payload.json
```

También puedes abrir desde Windows:

- Demo: <http://localhost:8000>
- Swagger: <http://localhost:8000/docs>
- Salud: <http://localhost:8000/health>

WSL2 reenvía el puerto a Windows automáticamente. Si `localhost` no responde,
prueba `http://127.0.0.1:8000` o la IP de WSL (`hostname -I`).

> **Mantén abierta la terminal de Ubuntu.** Si WSL se apaga por inactividad o
> cierras la sesión, Docker detiene el contenedor. Al volver a entrar, ejecuta
> `docker compose up -d --wait` y espera a que diga `Healthy` antes de hacer la
> demo.

## 4. Evidencia para entregar

| Evidencia | Cómo se obtiene |
|---|---|
| Contenedor arriba | `docker compose ps` |
| HTTP 200 | `curl -i .../health` (primera línea) |
| Predicción | `curl .../predict` con `tests/payload.json` |
| Swagger | Captura de `http://localhost:8000/docs` |
| Versión | Campo `model_version` de la respuesta |
| Salud de Docker | `docker inspect --format='{{.State.Health.Status}}' saber11-api` |

Guarda las salidas en `reports/evidencias.txt` o en el README de tu equipo.

## 5. Detener y reconstruir

```bash
docker compose down          # detiene y elimina el contenedor
docker compose up --build    # reconstruye si cambió el código o el modelo
docker compose logs -f api   # logs en vivo
```

## 6. Build manual (sin Compose)

```bash
docker build -t saber11-ml-service:1.0.0 .
docker run --rm -p 8000:8000 saber11-ml-service:1.0.0
```

## 7. Extensión opcional: nube

Si el equipo termina antes y quiere una URL pública, el repositorio incluye
`render.yaml`. En Render: **New → Blueprint → selecciona el repo → Apply**. El
plan free se duerme por inactividad y la primera petición tarda ~50 s. Esto es
una **extensión**, no un requisito del taller.

Alternativa sin cuenta: `cloudflared tunnel --url http://localhost:8000` desde
WSL o Windows.

## Diagnóstico

| Síntoma | Causa | Solución |
|---|---|---|
| `docker: command not found` en WSL | Integración desactivada | Docker Desktop → WSL Integration → Ubuntu |
| `Cannot connect to the Docker daemon` | Daemon apagado | `sudo service docker start` |
| `port is already allocated` | Otro contenedor usa 8000 | `docker compose down` o cambia a `8001:8000` |
| `localhost:8000` no abre en Windows | Reenvío de puertos | Usa `127.0.0.1`, `hostname -I` o reinicia WSL (`wsl --shutdown`) |
| El contenedor "reinicia" solo | WSL se apagó por inactividad | Reabre Ubuntu y `docker compose up -d --wait` |
| Build falla en `COPY models/model.joblib` | Falta el artefacto | `uv run dvc repro` |
| `/health` devuelve 503 | Modelo no cargó | `docker compose logs api` |
| `422` en `/predict` | Campo faltante o extra | Revisa `tests/payload.json` |
| La imagen pesa ~350 MB | scikit-learn y pandas | Es normal para el taller |
