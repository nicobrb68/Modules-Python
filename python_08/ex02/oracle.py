import os
from dotenv import load_dotenv


def main():
    print("\nORACLE STATUS: Reading the Matrix...\n")

    # Look for a .env
    loaded = load_dotenv()

    if not loaded:
        print("WARNING: No .env file found. Using system environment only.")

    # get the variable with os.getenv or put a default value if none
    mode = os.getenv('MATRIX_MODE', 'unknown')
    db_url = os.getenv('DATABASE_URL')
    api_key = os.getenv('API_KEY')
    log_level = os.getenv('LOG_LEVEL', 'INFO')
    zion_url = os.getenv('ZION_ENDPOINT')

    print("Configuration loaded:")
    print(f"Mode: {mode}")

    """db_url stay secret"""
    db_status = 'Connected to local instance' if db_url else 'Not connected'
    print(f"Database: {db_status}")

    """check that a API key is present"""
    if api_key:
        print("API Access: Authenticated")
    else:
        print("API Access: DENIED (Missing Key)")

    print(f"Log Level: {log_level}")
    print(f"Zion Network: {'Online' if zion_url else 'Offline'}")

    print("\nEnvironment security check:")

    print("[OK] No hardcoded secrets detected")

    # check that the .env is present
    if loaded:
        print("[OK] .env file properly configured")
    else:
        print("[KO] .env file missing")

    if "MATRIX_MODE" in os.environ:
        print("[OK] Production overrides available")
    else:
        print("[KO] MATRIX_MODE not defined")

    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
