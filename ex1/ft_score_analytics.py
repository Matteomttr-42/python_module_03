import sys


def make_lst() -> list[int]:
    lst_new: list[int] = []
    lst_size: int = len(sys.argv)
    i: int = 1
    j: int = 0
    while i < lst_size:
        try:
            int(sys.argv[i])
        except (ValueError):
            print(f"Invalid parameter: '{sys.argv[i]}'")
        else:
            lst_new.append(int(sys.argv[i]))
            j += 1
        i += 1
    return lst_new


def main() -> None:
    print("=== Player Score Analytics ===")

    lst_score: list[int] = []
    lst_score = make_lst()
    if (len(lst_score) == 0):
        print("No scores provided. "
              "Usage: python3 ft_score_analytics.py <score1> <score2> ...")
    else:
        print(f"\nScores processed: {lst_score}")
        print(f"Totalplayers: {len(lst_score)}")
        print(f"Total score: {sum(lst_score)}")
        print(f"Average score: {sum(lst_score)/len(lst_score)}")
        print(f"High score: {max(lst_score)}")
        print(f"Low score: {min(lst_score)}")
        print(f"Score range: {max(lst_score) - min(lst_score)}")


if __name__ == "__main__":
    main()
