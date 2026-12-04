# Modelo de datos

## Entrada · StudentProfile

| Campo | Tipo | Ejemplo | Nulo |
|---|---|---|---|
| `cole_area_ubicacion` | string | `URBANO` | No |
| `cole_calendario` | string | `A` | No |
| `cole_caracter` | string | `ACADÉMICO` | No |
| `cole_jornada` | string | `COMPLETA` | No |
| `cole_naturaleza` | string | `OFICIAL` | No |
| `estu_genero` | string | `F` | No |
| `fami_educacionmadre` | string | `Secundaria (Bachillerato) completa` | No |
| `fami_educacionpadre` | string | `Primaria completa` | No |
| `fami_estratovivienda` | string | `Estrato 2` | No |
| `fami_personashogar` | string | `3 a 4` | No |
| `fami_tienecomputador` | enum `Si`/`No` | `Si` | No |
| `fami_tieneinternet` | enum `Si`/`No` | `Si` | No |

## Features del modelo

Categóricas: las seis primeras. Numéricas derivadas: `estrato`,
`educacion_madre_nivel`, `educacion_padre_nivel`, `personas_hogar`,
`tiene_computador`, `tiene_internet`.

## Salida · Prediction

| Campo | Tipo | Descripción |
|---|---|---|
| `prediction` | 0/1 | Clase según umbral |
| `label` | `alto`/`no_alto` | Etiqueta legible |
| `probability` | float [0,1] | Probabilidad de `alto` |
| `decision_threshold` | float | Umbral de decisión (0.5) |
| `score_reference` | float | Puntaje de referencia (300) |
| `model_version` | string | Versión del artefacto |
| `disclaimer` | string | Advertencia ética |

## Artefacto · ModelArtifact

```text
{
  pipeline: sklearn.pipeline.Pipeline,
  features: list[str],
  target: "alto_desempeno",
  positive_score: 300.0,
  decision_threshold: 0.5,
  version: "1.0.0",
  trained_at: ISO-8601,
  training_rows: int,
  params: dict
}
```

## Invariantes

1. `probability` siempre está en `[0, 1]`.
2. `prediction == 1` si y solo si `probability >= decision_threshold`.
3. El orden de `features` es estable entre entrenamiento e inferencia.
4. Ningún campo de identificación personal se usa como feature.
5. Los puntajes por área nunca entran al modelo.
