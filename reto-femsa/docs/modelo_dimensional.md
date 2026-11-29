# Modelo dimensional lógico

```mermaid
erDiagram
    DIM_TIEMPO ||--o{ DIM_ASIENTO : "fecha_contable"
    DIM_SOCIEDAD ||--o{ DIM_ASIENTO : "sociedad"
    DIM_ASIENTO ||--o{ FACT_LINEAS : "asiento_id"
    DIM_ASIENTO ||--o{ FACT_EVALUACIONES : "asiento_id"
    DIM_ASIENTO ||--o{ FACT_COLA_REVISION : "asiento_id"
    DIM_ASIENTO ||--o{ FACT_SENALES : "asiento_id"
    DIM_CUENTA ||--o{ FACT_LINEAS : "cuenta"
    DIM_REGLA ||--o{ FACT_EVALUACIONES : "regla_id"

    DIM_ASIENTO {
        string asiento_id PK
        string documento
        string moneda
        int lineas_en_asiento
        int reglas_con_coincidencia
        int reglas_no_evaluables
    }
    FACT_LINEAS {
        string asiento_id FK
        int linea
        string cuenta FK
        string familia
        string lado
        decimal importe
    }
    FACT_EVALUACIONES {
        string asiento_id FK
        string regla_id FK
        string estado_evaluacion
        string razon_evaluacion
    }
    FACT_COLA_REVISION {
        string asiento_id FK
        decimal importe_asiento
        bool monto_atipico
        string prioridad_propuesta
    }
    FACT_SENALES {
        string asiento_id FK
        string familia_cargo
        string familia_abono
        string estado_iqr
        string estado_ecdf
    }
    DIM_SOCIEDAD {
        string sociedad PK
        string pais
        string moneda
    }
    DIM_CUENTA {
        string cuenta PK
        string prefijo
        string familia
    }
    DIM_REGLA {
        string regla_id PK
        string combinacion
    }
    DIM_TIEMPO {
        date fecha PK
        string mes
        string trimestre
    }
```

| Hecho | Grano | Medidas |
|---|---|---|
| Fact_Lineas | una línea contable | importe, saldo, líneas sin mapeo |
| Fact_Evaluaciones | un asiento por regla | coincidencias, no evaluables |
| Fact_Cola_Revision | un asiento candidato | prioritarias, montos atípicos |
| Fact_Senales | asiento × par de familias | asientos con señal IQR/ECDF |

**Implementación en Power BI:** 7 tablas importadas desde OneDrive con Power Query, una tabla Calendario, 6 relaciones uno a muchos y 19 medidas DAX (cobertura, tasa de alerta, coincidencias, prioritarias, etc.).
