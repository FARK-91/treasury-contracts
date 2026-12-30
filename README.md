# treasury-contracts

Contrato compartido entre **Track A (MVP 1 — Ingesta)** y **Track B (MVP 2 — Avanza Motor)**.

- Documentación del contrato: [CONTRACT-GATE0.md](CONTRACT-GATE0.md)
- DDL PostgreSQL + `pgvector`: [sql/ingestion_v1.sql](sql/ingestion_v1.sql)
- Modelos Pydantic y hashing: `shared_contracts/`

## Instalación por tag de Git

```bash
pip install "git+https://<org>/treasury-contracts.git@v1.0.0"
```

## Pruebas unitarias

```bash
pytest tests/test_hashing.py tests/test_models.py -v
```
