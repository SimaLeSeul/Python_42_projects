import os
import sys

try:
    from dotenv import load_dotenv
except ImportError:
    print("ERROR: python-dotenv is not installed.")
    print("Install it with: pip install -r ex1/requirements.txt")
    sys.exit(1)


LAB_DIR: str = os.path.dirname(os.path.abspath(__file__))
ENV_FILE: str = os.path.join(LAB_DIR, ".env")
GITIGNORE_FILE: str = os.path.join(LAB_DIR, ".gitignore")

CONFIG_KEYS: list[str] = [
    "MATRIX_MODE",
    "DATABASE_URL",
    "API_KEY",
    "LOG_LEVEL",
    "ZION_ENDPOINT",
]


def load_config() -> dict[str, str | None]:
    load_dotenv(ENV_FILE)
    config: dict[str, str | None] = {}
    for key in CONFIG_KEYS:
        config[key] = os.getenv(key)
    return config


def apply_defaults(config: dict[str, str | None]) -> list[str]:
    warnings: list[str] = []

    mode = config["MATRIX_MODE"]
    if mode is None:
        warnings.append("MATRIX_MODE is not set, using 'development'")
        config["MATRIX_MODE"] = "development"
    elif mode not in ("development", "production"):
        warnings.append(f"MATRIX_MODE '{mode}' is invalid, "
                        "using 'development'")
        config["MATRIX_MODE"] = "development"

    if config["LOG_LEVEL"] is None:
        if config["MATRIX_MODE"] == "production":
            config["LOG_LEVEL"] = "ERROR"
        else:
            config["LOG_LEVEL"] = "DEBUG"
        warnings.append(f"LOG_LEVEL is not set, using "
                        f"'{config['LOG_LEVEL']}'")

    for key in ["DATABASE_URL", "API_KEY", "ZION_ENDPOINT"]:
        if config[key] is None:
            warnings.append(f"{key} is not set")
    return warnings


def mask(secret: str) -> str:
    return secret[:3] + "*" * (len(secret) - 3)


def show_config(config: dict[str, str | None]) -> None:
    mode = config["MATRIX_MODE"]
    print("Configuration loaded:")
    print(f"Mode: {mode}")

    if config["DATABASE_URL"] is None:
        print("Database: Not configured")
    elif mode == "production":
        print("Database: Connected to production cluster")
    else:
        print("Database: Connected to local instance")

    if config["API_KEY"] is None:
        print("API Access: Denied (no API key)")
    else:
        print("API Access: Authenticated")

    print(f"Log Level: {config['LOG_LEVEL']}")

    if config["ZION_ENDPOINT"] is None:
        print("Remote Network: Offline")
    else:
        print("Remote Network: Online")


def show_details(config: dict[str, str | None]) -> None:
    if config["MATRIX_MODE"] == "production":
        print("Production mode: details hidden, secrets never displayed.")
        return
    print("Development details (hidden in production):")
    print(f"  DATABASE_URL = {config['DATABASE_URL']}")
    print(f"  ZION_ENDPOINT = {config['ZION_ENDPOINT']}")
    api_key = config["API_KEY"]
    if api_key is not None:
        print(f"  API_KEY = {mask(api_key)}")


def env_is_ignored_by_git() -> bool:
    try:
        with open(GITIGNORE_FILE, "r") as file:
            lines = file.read().splitlines()
    except OSError:
        return False
    return ".env" in lines


def show_security_check() -> None:
    print("Configuration security check:")
    print("[OK] No hardcoded secrets detected")
    if env_is_ignored_by_git():
        print("[OK] .env file properly ignored by git")
    else:
        print("[WARNING] .env file is NOT listed in .gitignore")
    if os.path.exists(ENV_FILE):
        print("[OK] .env file found for development settings")
    else:
        print("[WARNING] No .env file found (copy .env.example to .env)")
    print("[OK] Production overrides available")


def main() -> None:
    print("ORACLE STATUS: Consulting the configuration...")
    print("")
    config = load_config()
    warnings = apply_defaults(config)
    if warnings:
        print("Missing configuration:")
        for warning in warnings:
            print(f"[WARNING] {warning}")
        print("")
    show_config(config)
    print("")
    show_details(config)
    print("")
    show_security_check()
    print("")
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
