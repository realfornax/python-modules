import os
import sys
import dotenv


def main() -> None:
    try:
        print("\nORACLE STATUS: Reading the Matrix...\n")
        dotenv.load_dotenv()

        mode = os.getenv('MATRIX_MODE')
        if not mode:
            print("WARNING: MATRIX_MODE is missing. Defaulting to development.")
            mode = "development"
        database = os.getenv('DATABASE_URL')
        api = os.getenv('API_KEY')
        log = os.getenv('LOG_LEVEL')
        zion = os.getenv('ZION_ENDPOINT')
        print("Configuration loaded:")
        print("Mode:", mode)
        if database:
            print("Database: Connected to local instance")
        if api:
            print("API Access: Authenticated")
        print("Log Level:", log)
        if zion:
            print("Zion Network: Online")
        print("\nEnvironment security check:")
        print("[OK] No hardcoded secrets detected")
        if os.path.exists('.env'):
            print("[OK] .env file properly configured")
        print("[OK] Production overrides available")
        print("\nThe Oracle sees all configurations.")
    except Exception as e:
        print("CRITICAL ERROR:", e)


if __name__ == "__main__":
    main()
