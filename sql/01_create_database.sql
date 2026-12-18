
-- OpenAI Data Extraction Pipeline
-- Database: openai_extraction
--
-- The database itself is created by Docker
-- using the POSTGRES_DB environment variable.
--
-- This script verifies the selected database.

SELECT current_database();
