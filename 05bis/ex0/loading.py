import importlib


REAGENTS: dict[str, str] = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
}


def check_reagent(name: str, description: str) -> bool:
    try:
        module = importlib.import_module(name)
    except ImportError:
        print(f"[MISSING] {name} - not installed")
        return False
    print(f"[OK] {name} ({module.__version__}) - {description}")
    return True


def show_install_help(missing: list[str]) -> None:
    print("To install the missing reagents:")
    print("  with pip:")
    print("    pip install -r ex0/requirements.txt")
    print(f"    (or one by one: pip install {' '.join(missing)})")
    print("  with Poetry:")
    print("    cd ex0 && poetry install")
    print("    poetry run python loading.py")


def show_pip_vs_poetry() -> None:
    print("pip vs Poetry:")
    print("  requirements.txt declares what to install; "
          "pip resolves it at install time.")
    print("  pyproject.toml declares the same constraints, "
          "and Poetry pins the resolved")
    print("  versions in poetry.lock so every install is identical.")


def main() -> None:
    print("REAGENT STATUS: Loading reagents...")
    print("")
    print("Checking dependencies:")
    missing: list[str] = []
    for name, description in REAGENTS.items():
        if not check_reagent(name, description):
            missing.append(name)
    print("")
    show_pip_vs_poetry()
    print("")
    if missing:
        show_install_help(missing)
    else:
        print("All reagents present and accounted for.")


if __name__ == "__main__":
    main()
