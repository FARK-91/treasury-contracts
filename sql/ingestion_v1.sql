CREATE EXTENSION IF NOT EXISTS vector;

CREATE SCHEMA IF NOT EXISTS ingestion;

CREATE TABLE IF NOT EXISTS ingestion.bank_movements (
    id BIGSERIAL PRIMARY KEY,
    bank_account_number VARCHAR(64) NOT NULL,
    movement_date DATE NOT NULL,
    reference VARCHAR(128) NOT NULL,
    description TEXT NOT NULL,
    amount NUMERIC(18, 2) NOT NULL,
    currency CHAR(3) NOT NULL,
    movement_type VARCHAR(10) NOT NULL CHECK (movement_type IN ('credit', 'debit')),
    erp_statement_line_id VARCHAR(128),
    dedup_hash CHAR(64) NOT NULL UNIQUE,
    status VARCHAR(20) NOT NULL DEFAULT 'pending',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (
        (movement_type = 'debit' AND amount < 0)
        OR (movement_type = 'credit' AND amount > 0)
    )
);

CREATE TABLE IF NOT EXISTS ingestion.markdown_documents (
    id BIGSERIAL PRIMARY KEY,
    source_filename VARCHAR(255) NOT NULL,
    content_md TEXT NOT NULL,
    embedding vector(1536),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
