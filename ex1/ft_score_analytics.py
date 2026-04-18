#!/usr/bin/python3
import sys


def main() -> None:
    num_arg = len(sys.argv)
    list_int = list()

    print("=== Player Score Analytics ===")
    for i in range(1, num_arg):
        try:
            list_int.append(int(sys.argv[i]))
        except Exception:
            print(f"Invalid parameter: '{sys.argv[i]}'")
    num_list = len(list_int)
    total_score = 0
    if num_list == 0:
        print(f"No scores provided. Usage: "
              f"python3 {sys.argv[0]} <score1> <score2> ...")
    else:
        print(f"Scores processed: {list_int}")
        print(f"Total players: {num_list}")
        for num in list_int:
            total_score += num
        print(f"Total score: {total_score}")
        print(f"Average score: {total_score / num_list:.1f}")
        print(f"High score: {max(list_int)}")
        print(f"Low score: {min(list_int)}")
        print(f"Score range: {max(list_int) - min(list_int)}")
    print()


if __name__ == "__main__":
    main()
