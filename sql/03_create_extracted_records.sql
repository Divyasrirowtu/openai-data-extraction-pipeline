
CREATE TABLE IF NOT EXISTS extracted_records (
    id BIGSERIAL PRIMARY KEY,
    source_text TEXT NOT NULL,
    extracted_data JSONB NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_extracted_records_created_at
ON extracted_records (created_at);
