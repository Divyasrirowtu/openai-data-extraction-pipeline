
from app.config.settings import settings
from app.database import check_database_connection


def main():

    print("=" * 55)
    print("       OPENAI DATA EXTRACTION PIPELINE")
    print("=" * 55)

    print("\nAPPLICATION CONFIGURATION")
    print("-" * 55)

    print(f"Environment : {settings.APP_ENV}")
    print(f"OpenAI Model: {settings.OPENAI_MODEL}")

    print("\nDATABASE CONFIGURATION")
    print("-" * 55)

    print(f"Database    : {settings.DB_NAME}")
    print(f"Host        : {settings.DB_HOST}")
    print(f"Port        : {settings.DB_PORT}")
    print(f"Username    : {settings.DB_USER}")

    print("\nDATABASE CONNECTION TEST")
    print("-" * 55)

    if check_database_connection():
        print("PostgreSQL Connection: SUCCESS")
    else:
        print("PostgreSQL Connection: FAILED")

    print("\nStep 2 database verification finished.")


if __name__ == "__main__":
    main()
