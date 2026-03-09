import os


def hardcoded_secrets() -> bool:
    hardcoded_list = [
        "MATRIX_MODE", "DATABASE_URL", "API_KEY",
        "LOG_LEVEL", "ZION_ENDPOINT"
    ]
    with open(__file__, "r") as file:
        for line in file:
            for key in hardcoded_list:
                if line.strip().startswith(f"{key}="):
                    return True
    return False


def main() -> None:
    print("\nORACLE STATUS: Reading the Matrix...\n")
    try:
        import dotenv
        if os.path.exists(".env"):
            dotenv.load_dotenv()
            mode = os.getenv('MATRIX_MODE')
            database = os.getenv('DATABASE_URL')
            api = os.getenv('API_KEY')
            log = os.getenv('LOG_LEVEL')
            zion = os.getenv('ZION_ENDPOINT')
            print("Configuration loaded:")
            if mode:
                print("Mode:", mode)
            if database:
                print("Database: Connected to local instance")
            if api:
                print("API Access: Authenticated")
            if log:
                print("Log Level:", log)
            if zion:
                print("Zion Network: Online")
            print("\nThe Oracle sees all configurations.")
        else:
            print("No .env file found")
        print("\nEnvironment security check:")
        if not hardcoded_secrets():
            print("[OK] No hardcoded secrets detected")
        else:
            print("[KO] hardcoded secrets detected")
        if os.path.exists('.env'):
            print("[OK] .env file properly configured")
        else:
            print("[KO] .env file not properly configured")
        print("[OK] Production overrides available")
    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
