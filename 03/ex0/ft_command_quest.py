import sys

if __name__ == "__main__":
    print("=== Command Quest ===")
    argc: int = len(sys.argv)
    i: int = 1
    print(f"Program name: {sys.argv[0]}")
    if (argc == 1):
        print("No arguments provided!")
    else:
        print(f"Arguments received: {argc - 1}")
        while i < argc:
            print(f"Argument {i}: {sys.argv[i]}")
            i += 1
        print(f"Total arguments: {argc}")
