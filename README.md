# OpenAI Data Extraction Pipeline

## Project Overview

The OpenAI Data Extraction Pipeline is a Python-based ETL project that extracts structured information from unstructured text using the OpenAI API, transforms and validates the extracted data, and stores the results in PostgreSQL.

## Project Objectives

- Extract useful information from unstructured text.
- Use OpenAI API for intelligent data extraction.
- Clean and standardize extracted information.
- Validate records before database insertion.
- Store structured data in PostgreSQL.
- Build a modular and reusable ETL pipeline.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| OpenAI API | Information extraction |
| PostgreSQL | Database storage |
| SQLAlchemy | Database connectivity |
| Pandas | Data processing |
| Pydantic | Data validation support |
| Pytest | Automated testing |
| Docker | Database containerization |

## Project Structure

```text
openai-data-extraction-pipeline/
│
├── app/
│   ├── config/
│   │   ├── settings.py
│   │   └── database.py
│   ├── extractors/
│   │   └── openai_extractor.py
│   ├── transformers/
│   │   └── data_transformer.py
│   ├── loaders/
│   │   └── database_loader.py
│   ├── pipeline.py
│   ├── database.py
│   └── main.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── logs/
├── sql/
├── tests/
├── .env.example
├── .gitignore
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## ETL Workflow

1. **Extraction:** OpenAI API extracts structured information from raw text.
2. **Transformation:** Field names and values are cleaned and standardized.
3. **Validation:** Invalid or empty records are rejected.
4. **Loading:** Validated data is inserted into PostgreSQL.
5. **Testing:** Automated tests verify the individual modules and pipeline.

## Installation

Clone the repository:

```bash
git clone https://github.com/Divyasrirowtu/openai-data-extraction-pipeline.git
cd openai-data-extraction-pipeline
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Environment Configuration

Create a `.env` file in the project root using `.env.example` as a template.

Configure:

```env
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4o-mini

DB_HOST=localhost
DB_PORT=5432
DB_NAME=openai_extraction
DB_USER=postgres
DB_PASSWORD=your_database_password

APP_ENV=development
LOG_LEVEL=INFO
```

Never commit your actual `.env` file or API key to GitHub.

## Start PostgreSQL

```bash
docker compose up -d
```

Check the container:

```bash
docker compose ps
```

## Run the Application

```bash
python -m app.main
```

## Run Tests

Run all automated tests:

```bash
python -m pytest tests -v
```

Check Python syntax:

```bash
python -m compileall app
```

## Database

The current implementation includes a PostgreSQL staging table named `extracted_records`, which stores the original source text, extracted JSON data, and record creation timestamp.

## Security

- Store API keys and database credentials in environment variables.
- Exclude `.env` and `.venv` from Git.
- Validate data before database insertion.
- Avoid exposing sensitive information in logs.

## Future Enhancements

- Batch data extraction.
- Retry handling and improved error logging.
- Advanced data quality checks.
- Additional extraction schemas.
- Pipeline monitoring and performance optimization.

## Author

**Divya Srilakshmi Rowtu**

GitHub: https://github.com/Divyasrirowtu

## Project Status

The project is being implemented in stages. Final completion should be confirmed after all integration tests, database checks, and deployment validations pass.