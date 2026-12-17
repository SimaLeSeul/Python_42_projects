import os
import site
import sys


def is_in_virtual_env() -> bool:
    return sys.prefix != sys.base_prefix


def show_open_laboratory() -> None:
    print("LABORATORY STATUS: You are working in the open")
    print("")
    print(f"Current Python: {sys.executable}")
    print("Virtual Environment: None detected")
    print("")
    print("WARNING: You are in the global environment!")
    print("Every reagent you install here leaks into the whole system.")
    print("")
    print("Global reagent installation path:")
    print(site.getsitepackages()[0])
    print("")
    print("To seal the laboratory, run:")
    print("python3 -m venv lab_env")
    print("source lab_env/bin/activate # On Unix")
    print("lab_env\\Scripts\\activate # On Windows")
    print("")
    print("Then run this program again.")


def show_sealed_laboratory() -> None:
    print("LABORATORY STATUS: The laboratory is sealed")
    print("")
    print(f"Current Python: {sys.executable}")
    print(f"Virtual Environment: {os.path.basename(sys.prefix)}")
    print(f"Environment Path: {sys.prefix}")
    print("")
    print("SUCCESS: You are working in an isolated environment!")
    print("Safe to install reagents without affecting")
    print("the global system.")
    print("")
    print("Reagent installation path:")
    print(site.getsitepackages()[0])
    print("")
    print("Global reagent path (left untouched):")
    print(site.getsitepackages([sys.base_prefix])[0])


def main() -> None:
    if is_in_virtual_env():
        show_sealed_laboratory()
    else:
        show_open_laboratory()


if __name__ == "__main__":
    main()
