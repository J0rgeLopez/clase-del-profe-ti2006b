# Datos (no versionados)

Coloca aquí los CSV preparados por el equipo Atlas a partir de la base sintética
`AnalisisDeRegistros_Datos.xlsx` del COE de Auditoría FEMSA:

| Archivo | Grano | Filas |
|---|---|---|
| `asientos.csv` | un asiento (sociedad + ejercicio + documento) | 84,893 |
| `lineas.csv` | una línea contable | 200,000 |
| `evaluaciones.csv` | un asiento por regla (R01–R05) | 424,465 |
| `cola_revision.csv` | un asiento candidato a revisión (septiembre) | 1,032 |
| `contrapartes.csv` | asiento × prefijo × par de familias | 1,164 |
| `senales_dashboard.csv` | asiento × par, con IQR y cola ECDF | 9,980 |
| `relaciones.csv` | conteos por sociedad, moneda y par de familias | 53 |

Los archivos están en `.gitignore`: son material del socio formador y no se publican.
