import sys


def main() -> None:
    print("=== Command Quest ===")

    lst_size: int = len(sys.argv)
    print(f"Program name: {sys.argv[0]}")
    if (lst_size < 2):
        print("No arguments provided!")
    else:
        print(f"Arguments received: {lst_size - 1}")
        i: int = 1
        while i < lst_size:
            print(f"Argument {i}: {sys.argv[i]}")
            i += 1
    print(f"Total arguments: {lst_size}")


if __name__ == "__main__":
    main()
