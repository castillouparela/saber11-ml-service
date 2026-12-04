"""Evaluación del modelo sobre el conjunto de prueba."""

from __future__ import annotations

import json

import joblib
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    brier_score_loss,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)

from saber11_ml_service.config import (
    FEATURE_COLUMNS,
    METRICS_MD_PATH,
    METRICS_PATH,
    MODEL_PATH,
    TARGET_NAME,
    TEST_PATH,
    load_params,
)


def main() -> None:
    params = load_params()
    artifact = joblib.load(MODEL_PATH)
    pipeline = artifact["pipeline"]
    test = pd.read_parquet(TEST_PATH)
    X = test[FEATURE_COLUMNS]
    y = test[TARGET_NAME]

    probabilities = pipeline.predict_proba(X)[:, 1]
    predictions = (probabilities >= float(artifact["decision_threshold"])).astype(int)

    tn, fp, fn, tp = confusion_matrix(y, predictions, labels=[0, 1]).ravel()
    majority = float(max(y.mean(), 1 - y.mean()))
    metrics = {
        "model_version": artifact["version"],
        "trained_at": artifact["trained_at"],
        "n_train": int(artifact["training_rows"]),
        "n_test": len(test),
        "positive_rate": round(float(y.mean()), 4),
        "threshold_score": float(params["prepare"]["threshold"]),
        "decision_threshold": float(artifact["decision_threshold"]),
        "roc_auc": round(float(roc_auc_score(y, probabilities)), 4),
        "accuracy": round(float(accuracy_score(y, predictions)), 4),
        "precision": round(float(precision_score(y, predictions, zero_division=0)), 4),
        "recall": round(float(recall_score(y, predictions, zero_division=0)), 4),
        "f1": round(float(f1_score(y, predictions, zero_division=0)), 4),
        "brier": round(float(brier_score_loss(y, probabilities)), 4),
        "baseline_accuracy": round(majority, 4),
        "confusion_matrix": {"tn": int(tn), "fp": int(fp), "fn": int(fn), "tp": int(tp)},
    }

    METRICS_PATH.parent.mkdir(parents=True, exist_ok=True)
    METRICS_PATH.write_text(
        json.dumps(metrics, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    markdown = f"""# Métricas del modelo

| Métrica | Valor |
|---|---:|
| ROC-AUC | {metrics["roc_auc"]:.4f} |
| Exactitud (accuracy) | {metrics["accuracy"]:.4f} |
| Precisión | {metrics["precision"]:.4f} |
| Recall | {metrics["recall"]:.4f} |
| F1 | {metrics["f1"]:.4f} |
| Brier score | {metrics["brier"]:.4f} |
| Línea base (clase mayoritaria) | {metrics["baseline_accuracy"]:.4f} |

- Filas de entrenamiento: {metrics["n_train"]:,}
- Filas de prueba: {metrics["n_test"]:,}
- Tasa de positivos (≥ {metrics["threshold_score"]:.0f} puntos): {metrics["positive_rate"]:.1%}
- Matriz de confusión: TN={tn}, FP={fp}, FN={fn}, TP={tp}
- Versión del modelo: {metrics["model_version"]} ({metrics["trained_at"]})
"""
    METRICS_MD_PATH.write_text(markdown, encoding="utf-8")
    print(f"OK evaluate: ROC-AUC={metrics['roc_auc']:.4f} accuracy={metrics['accuracy']:.4f}")


if __name__ == "__main__":
    main()
