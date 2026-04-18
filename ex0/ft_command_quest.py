#!/usr/bin/python3
import sys


def main() -> None:
    num_arg = len(sys.argv)

    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")
    if num_arg == 1:
        print("No arguments provided")
    else:
        print(f"Arguments received: {num_arg - 1}")
        for i in range(1, num_arg):
            print(f"Arguments {i}: {sys.argv[i]}")
        print(f"Total arguments: {num_arg}")


if __name__ == "__main__":
    main()
