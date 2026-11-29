# Reto FEMSA · Análisis de registros que incumplen la devengación contable

Repositorio individual de **Jorge López Martínez (A01385731)** · Equipo Atlas · TI2006B Gpo 303.

Socio formador: **Auditoría Interna FEMSA, Vertical Financiera** (entidad auditada: Coca-Cola FEMSA, KOF).

## Qué hay aquí

| Ruta | Contenido |
|---|---|
| [`notebooks/01_exploracion_reto_femsa.ipynb`](notebooks/01_exploracion_reto_femsa.ipynb) | Exploración, calidad, reglas de negocio, indicadores, cola de revisión y modelo dimensional (etapas 1–4) |
| [`docs/modelo_dimensional.md`](docs/modelo_dimensional.md) | Modelo dimensional lógico y su implementación en Power BI |
| [`data/`](data/) | Instrucciones para colocar los CSV (no versionados) |

## Etapas cubiertas
1. **Entendimiento** del socio formador y del proceso contable (FAR, cuentas por pagar, capitalización).
2. **Preparación de datos:** clave de asiento, tipos, nulos, integridad y diccionario.
3. **Reglas de negocio:** correlaciones R01–R05 evaluadas dentro de cada asiento.
4. **Visualización:** tablero en Power BI (Resumen · Cola de revisión · Montos y relaciones).

## Cómo reproducir
```bash
pip install pandas numpy matplotlib jupyter
# copiar los CSV en reto-femsa/data/
jupyter notebook reto-femsa/notebooks/01_exploracion_reto_femsa.ipynb
```

## Resultados clave
- 200,000 líneas → **84,893 asientos**, todos cuadran en su moneda.
- **Cobertura 66.8%** · **Tasa de alerta 7.8%** (4,449 asientos).
- **R02 (efectivo + gastos) = 72%** de las coincidencias → se requieren excepciones acordadas.
- Cola de septiembre: **1,032 candidatos, 235 prioritarios** (207 por monto atípico).
