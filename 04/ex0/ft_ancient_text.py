import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return
    print("=== Cyber Archives Recovery ===")
    file_name: str = sys.argv[1]
    print(f"Accessing file '{file_name}'")

    try:
        file: typing.IO[str] = open(file_name, "r")
    except OSError as error:
        print(f"Error opening file '{file_name}': {error}")
        return

    try:
        content: str = file.read()
    except (OSError, ValueError) as error:
        print(f"Error reading file '{file_name}': {error}")
        file.close()
        return
    file.close()

    print("---")
    print("")
    print(content)
    print("---")
    print(f"File '{file_name}' closed.")


if __name__ == "__main__":
    main()
