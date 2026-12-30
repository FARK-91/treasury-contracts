# Contrato Gate 0 — `treasury-contracts` (`v1.0.0`)

Contrato compartido entre **Track A (MVP 1 — Ingesta)** y **Track B (MVP 2 — Avanza Motor)** para el esquema `ingestion` en PostgreSQL.

## 1. Propiedad de esquemas y permisos
- **Esquema `ingestion`:** propiedad exclusiva de **Track A** (productor). Track B solo realiza `SELECT` con el usuario `svc_webapp`.
- **Esquema `reconciliation`:** propiedad exclusiva de **Track B**. No forma parte de este contrato.

## 2. Los 5 elementos obligatorios del Gate 0

| # | Elemento | Especificación |
|---|---|---|
| 1 | `erp_statement_line_id` | `VARCHAR(128) NULL` en `ingestion.bank_movements`. Permite correlacionar el movimiento bancario con la línea del extracto en el ERP cuando exista. |
| 2 | `bank_account_number` + `currency` | `VARCHAR(64) NOT NULL` + `CHAR(3) NOT NULL` (código ISO 4217 en mayúsculas, ej. `VES`, `USD`). |
| 3 | Tabla de documentos `.md` con `pgvector` | `ingestion.markdown_documents` con columna `embedding vector(1536)` (aprobado por Track A). |
| 4 | `dedup_hash` | `CHAR(64) NOT NULL UNIQUE`. Calculado exclusivamente mediante `shared_contracts.hashing.compute_dedup_hash()` (SHA-256 sobre `bank_account_number\|movement_date\|reference\|amount_2dec\|currency\|occurrence_index`). `occurrence_index` (por defecto `0`) distingue movimientos legítimamente idénticos dentro del mismo extracto. |
| 5 | `NUMERIC(18,2)` + convención de signos | `amount NUMERIC(18,2) NOT NULL`. **Cargo (`debit`) = negativo (`< 0`)**. **Abono (`credit`) = positivo (`> 0`)** (aprobado por Track A). Validado por `CHECK` en PostgreSQL y por `BankMovementContract` en Pydantic (que además normaliza `currency` a mayúsculas). |

## 3. Control de cambios (SemVer)
Tras etiquetar `v1.0.0`, todo cambio al esquema `ingestion` requiere PR en `treasury-contracts` con aprobación de **Track A y PM**:
- `v1.x.0`: cambios compatibles hacia atrás (columnas opcionales, nuevos índices).
- `v2.0.0`: cambios disruptivos coordinados entre ambos tracks.

## 4. Validación incluida
- `tests/test_hashing.py`: determinismo y sensibilidad de `compute_dedup_hash`.
- `tests/test_models.py`: `NUMERIC(18,2)`, moneda, cuenta, `erp_statement_line_id` y convención de signos en `BankMovementContract`.
- `tests/test_ddl_ingestion.py`: aplicación de `sql/ingestion_v1.sql` en PostgreSQL con `pgvector`.
