"""Ingesta reproducible del conjunto de datos.

Fuente: Resultados únicos Saber 11, ICFES, publicados en datos.gov.co.
Documentación del conjunto: https://www.datos.gov.co/d/kgxf-xxbe
"""

from __future__ import annotations

import os
import time
from pathlib import Path

import httpx
import pandas as pd

from saber11_ml_service.config import RAW_FEATURES, RAW_PATH, TARGET_COLUMN, load_params

RETRIES = 3
TIMEOUT_SECONDS = 90


def build_query(params: dict) -> dict[str, str]:
    """Construye una consulta SoQL estable para el API de Socrata."""
    select = ",".join([*RAW_FEATURES, TARGET_COLUMN])
    return {
        "$select": select,
        "$where": f"periodo='{params['periodo']}'",
        "$order": ":id",
        "$limit": str(params["limit"]),
    }


def download_dataset(params: dict) -> pd.DataFrame:
    headers = {"User-Agent": "saber11-ml-service/1.0 (workshop EstudIA)"}
    token = os.getenv("SOCRATA_APP_TOKEN")
    if token:
        headers["X-App-Token"] = token

    last_error: Exception | None = None
    for attempt in range(1, RETRIES + 1):
        try:
            response = httpx.get(
                params["source"],
                params=build_query(params),
                headers=headers,
                timeout=TIMEOUT_SECONDS,
            )
            response.raise_for_status()
            rows = response.json()
            if not rows:
                raise ValueError("La consulta no devolvió filas. Revisa el periodo en params.yaml.")
            return pd.DataFrame(rows)
        except Exception as exc:  # noqa: BLE001 - reintentamos errores de red/HTTP
            last_error = exc
            if attempt < RETRIES:
                time.sleep(2 * attempt)
    raise RuntimeError(f"No fue posible descargar el dataset: {last_error}") from last_error


def validate(df: pd.DataFrame) -> None:
    expected = {*RAW_FEATURES, TARGET_COLUMN}
    missing = expected.difference(df.columns)
    if missing:
        raise ValueError(f"Faltan columnas en la respuesta: {sorted(missing)}")
    if len(df) < 1_000:
        raise ValueError(f"Muy pocas filas ({len(df)}); revisa filtros y conexión.")
    if df[TARGET_COLUMN].isna().all():
        raise ValueError("La columna objetivo viene vacía.")


def main() -> None:
    params = load_params()["ingest"]
    df = download_dataset(params)
    validate(df)
    output = Path(RAW_PATH)
    output.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output, index=False, encoding="utf-8")
    print(f"OK ingest: {len(df):,} filas -> {output}")


if __name__ == "__main__":
    main()
