import sys


def main() -> None:

    print("=== Command Quest ===")
    prog: str = sys.argv[0]
    if len(sys.argv) < 2:
        print("No arguments provided!")
        print(f"Program name: {prog}")
        print(f"Total arguments: {len(sys.argv)} ")
        return

    print(f"Program name: {prog}")
    print(f"Arguments received: {len(sys.argv) - 1}")
    a: int = 1
    while a < len(sys.argv):
        print(f"Argument {a}: {sys.argv[a]}")
        a += 1
    print(f"Total arguments: {a}")


if __name__ == "__main__":
    main()
