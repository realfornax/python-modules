import os
import sys
import dotenv


def main() -> None:
    print("\nORACLE STATUS: Reading the Matrix...\n")
    dotenv.load_dotenv()

    mode = os.getenv('MATRIX_MODE')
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
    print("Log level::", log)
    if zion:
        print("Zion Network: Online")


if __name__ == "__main__":
    main()
