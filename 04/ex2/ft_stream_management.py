import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    file_name: str = sys.argv[1]
    print(f"Accessing file '{file_name}'")

    try:
        file: typing.IO[str] = open(file_name, "r")
    except OSError as error:
        print(f"[STDERR] Error opening file '{file_name}': {error}",
              file=sys.stderr)
        return

    try:
        content: str = file.read()
    except (OSError, ValueError) as error:
        print(f"[STDERR] Error reading file '{file_name}': {error}",
              file=sys.stderr)
        file.close()
        return
    file.close()

    print("---")
    print("")
    print(content)
    print("---")
    print(f"File '{file_name}' closed.")

    new_content: str = ""
    for line in content.splitlines():
        new_content += line + "#\n"

    print("")
    print("Transform data:")
    print("---")
    print("")
    print(new_content)
    print("---")

    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    try:
        new_name: str = sys.stdin.readline()
    except KeyboardInterrupt:
        new_name = ""
    new_name = new_name.rstrip("\n")
    if new_name == "":
        print("Not saving data.")
        return

    print(f"Saving data to '{new_name}'")
    try:
        new_file: typing.IO[str] = open(new_name, "w")
    except (OSError, ValueError) as error:
        print(f"[STDERR] Error opening file '{new_name}': {error}",
              file=sys.stderr)
        print("Data not saved.")
        return

    try:
        new_file.write(new_content)
    except OSError as error:
        print(f"[STDERR] Error writing file '{new_name}': {error}",
              file=sys.stderr)
        print("Data not saved.")
        new_file.close()
        return
    new_file.close()
    print(f"Data saved in file '{new_name}'.")


if __name__ == "__main__":
    main()
