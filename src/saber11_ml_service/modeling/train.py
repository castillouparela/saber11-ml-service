"""Entrenamiento del clasificador y persistencia del artefacto."""

from __future__ import annotations

from datetime import UTC, datetime

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

from saber11_ml_service.config import (
    CATEGORICAL_FEATURES,
    FEATURE_COLUMNS,
    MODEL_PATH,
    NUMERIC_FEATURES,
    TARGET_NAME,
    TRAIN_PATH,
    load_params,
)


def build_pipeline(train_params: dict) -> Pipeline:
    """Pipeline único: preprocesamiento + clasificador.

    Guardar el pipeline completo evita que la API reimplemente la limpieza.
    """
    preprocessor = ColumnTransformer(
        transformers=[
            (
                "categoricas",
                OneHotEncoder(handle_unknown="ignore", sparse_output=False),
                CATEGORICAL_FEATURES,
            ),
            ("numericas", SimpleImputer(strategy="median"), NUMERIC_FEATURES),
        ]
    )
    classifier = HistGradientBoostingClassifier(
        max_iter=int(train_params["max_iter"]),
        learning_rate=float(train_params["learning_rate"]),
        max_leaf_nodes=int(train_params["max_leaf_nodes"]),
        l2_regularization=float(train_params["l2_regularization"]),
        early_stopping=True,
        validation_fraction=0.1,
        random_state=int(train_params["random_state"]),
    )
    return Pipeline([("preprocesamiento", preprocessor), ("modelo", classifier)])


def main() -> None:
    params = load_params()
    train = pd.read_parquet(TRAIN_PATH)
    X = train[FEATURE_COLUMNS]
    y = train[TARGET_NAME]

    pipeline = build_pipeline(params["train"])
    pipeline.fit(X, y)

    artifact = {
        "pipeline": pipeline,
        "features": FEATURE_COLUMNS,
        "target": TARGET_NAME,
        "positive_score": float(params["prepare"]["threshold"]),
        "decision_threshold": 0.5,
        "version": "1.0.0",
        "trained_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "training_rows": len(X),
        "params": params["train"],
    }
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(artifact, MODEL_PATH)
    print(f"OK train: {len(X):,} filas -> {MODEL_PATH} ({MODEL_PATH.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
