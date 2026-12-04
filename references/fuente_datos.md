# Fuente de datos

## Cita

Instituto Colombiano para la Evaluación de la Educación (ICFES). *Resultados
únicos Saber 11*. Publicado en datos.gov.co. Conjunto `kgxf-xxbe`.

- Página: <https://www.datos.gov.co/d/kgxf-xxbe>
- API: <https://www.datos.gov.co/resource/kgxf-xxbe.json>
- Consulta usada:

```text
$select=periodo,cole_area_ubicacion,cole_calendario,cole_caracter,
cole_jornada,cole_naturaleza,estu_genero,fami_educacionmadre,
fami_educacionpadre,fami_estratovivienda,fami_personashogar,
fami_tienecomputador,fami_tieneinternet,punt_global
$where=periodo='20221'
$order=:id
$limit=25000
```

## Términos

Los datos son públicos y anonimizados por la entidad publicadora. Su uso debe
respetar los términos de datos.gov.co y la finalidad educativa del taller. No
intentes reidentificar personas ni cruces con otras fuentes.

## Nota metodológica

El conjunto se publica como “resultados únicos”; el corte 2022-1 contiene 20.049
registros. No es una muestra aleatoria certificada de todos los estudiantes del
país, por lo que las métricas del modelo aplican a este corte y no deben
generalizarse sin validación adicional.

## Reproducibilidad

El CSV se descarga en tiempo de ejecución y no se versiona. `dvc.lock` guarda su
hash. Si el portal cambia el recurso, el pipeline puede fallar o producir otro
hash; en ese caso revisa la consulta y documenta el nuevo corte.
