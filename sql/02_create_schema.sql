
-- OpenAI Data Extraction Pipeline
-- Database initialization verification

SELECT
    current_database() AS database_name,
    current_user AS database_user,
    current_schema() AS active_schema;

-- List currently available schemas

SELECT schema_name
FROM information_schema.schemata
ORDER BY schema_name;
