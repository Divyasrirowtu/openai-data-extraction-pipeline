
from app.config.settings import settings


def main():

    print("=" * 55)
    print("       OPENAI DATA EXTRACTION PIPELINE")
    print("=" * 55)

    print("\nPROJECT CONFIGURATION")
    print("-" * 55)

    print(f"Environment : {settings.APP_ENV}")
    print(f"OpenAI Model: {settings.OPENAI_MODEL}")

    print("\nDATABASE CONFIGURATION")
    print("-" * 55)

    print(f"Database    : {settings.DB_NAME}")
    print(f"Host        : {settings.DB_HOST}")
    print(f"Port        : {settings.DB_PORT}")
    print(f"Username    : {settings.DB_USER}")

    if settings.OPENAI_API_KEY:
        print("\nOpenAI API Key: Configured")
    else:
        print("\nOpenAI API Key: Not configured yet")

    print("\nProject setup completed successfully!")

    print("Ready for database schema implementation.")


if __name__ == "__main__":
    main()
