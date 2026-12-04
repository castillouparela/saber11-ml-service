"""Limpieza, variables derivadas y partición train/test."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split

from saber11_ml_service.config import (
    FEATURE_COLUMNS,
    FIGURES_DIR,
    RAW_FEATURES,
    RAW_PATH,
    TARGET_COLUMN,
    TARGET_NAME,
    TEST_PATH,
    TRAIN_PATH,
    load_params,
)
from saber11_ml_service.plots import save_target_distribution

EDUCATION_LEVEL = {
    "Ninguno": 0,
    "Primaria incompleta": 1,
    "Primaria completa": 2,
    "Secundaria (Bachillerato) incompleta": 3,
    "Secundaria (Bachillerato) completa": 4,
    "Técnica o tecnológica incompleta": 5,
    "Técnica o tecnológica completa": 6,
    "Educación profesional incompleta": 6,
    "Educación profesional completa": 7,
    "Postgrado": 8,
}

HOUSEHOLD_SIZE = {
    "1 a 2": 1.5,
    "3 a 4": 3.5,
    "5 a 6": 5.5,
    "7 a 8": 7.5,
    "9 o más": 10.0,
}


def _clean_category(series: pd.Series) -> pd.Series:
    return (
        series.fillna("Sin dato")
        .astype(str)
        .str.strip()
        .replace({"": "Sin dato", "nan": "Sin dato", "None": "Sin dato"})
    )


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    """Deriva variables numéricas interpretables a partir del formulario."""
    out = df.copy()
    for column in RAW_FEATURES:
        out[column] = _clean_category(out[column])

    out["estrato"] = (
        out["fami_estratovivienda"].str.extract(r"(\d)", expand=False).astype(float).fillna(0.0)
    )
    out.loc[out["fami_estratovivienda"].eq("Sin Estrato"), "estrato"] = 0.0

    out["educacion_madre_nivel"] = out["fami_educacionmadre"].map(EDUCATION_LEVEL)
    out["educacion_padre_nivel"] = out["fami_educacionpadre"].map(EDUCATION_LEVEL)
    out["personas_hogar"] = out["fami_personashogar"].map(HOUSEHOLD_SIZE)
    out["tiene_computador"] = out["fami_tienecomputador"].eq("Si").astype(int)
    out["tiene_internet"] = out["fami_tieneinternet"].eq("Si").astype(int)
    return out


def build_target(df: pd.DataFrame, threshold: float) -> pd.Series:
    scores = pd.to_numeric(df[TARGET_COLUMN], errors="coerce")
    return (scores >= threshold).astype(int).rename(TARGET_NAME)


def main() -> None:
    params = load_params()
    prepare = params["prepare"]
    raw = pd.read_csv(RAW_PATH)
    featured = build_features(raw)
    featured[TARGET_NAME] = build_target(featured, float(prepare["threshold"]))
    featured[TARGET_COLUMN] = pd.to_numeric(featured[TARGET_COLUMN], errors="coerce")
    featured = featured.dropna(subset=[TARGET_COLUMN]).reset_index(drop=True)

    train, test = train_test_split(
        featured,
        test_size=float(prepare["test_size"]),
        random_state=int(prepare["random_state"]),
        stratify=featured[TARGET_NAME],
    )

    columns = [*FEATURE_COLUMNS, TARGET_NAME, TARGET_COLUMN]
    Path(TRAIN_PATH).parent.mkdir(parents=True, exist_ok=True)
    train[columns].to_parquet(TRAIN_PATH, index=False)
    test[columns].to_parquet(TEST_PATH, index=False)

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    save_target_distribution(
        train[TARGET_NAME].value_counts().sort_index(),
        FIGURES_DIR / "target_distribution.svg",
    )
    print(
        f"OK prepare: train={len(train):,} test={len(test):,} "
        f"positivos_train={train[TARGET_NAME].mean():.1%}"
    )


if __name__ == "__main__":
    main()
