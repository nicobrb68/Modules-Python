import sys


def main() -> None:
    print("=== Player Score Analytics ===")

    if len(sys.argv) < 2:
        message: str = "No scores provided. Usage: "
        print(f"{message}python3 ft_score_analytics.py <score1> <score2> ...")
        return
    try:
        print(f"Scores processed: {[int(argv) for argv in sys.argv[1:]]}")
    except ValueError as e:
        print("The score must be a number !", e)
        return

    print("Total players:", len(sys.argv) - 1)
    print("Total score:", sum(int(argv) for argv in sys.argv[1:]))

    total: int = sum(int(argv) for argv in sys.argv[1:])
    average: float = total / (len(sys.argv) - 1)
    print(f"Average score: {average:.2f}")
    score_list: list[int] = [int(argv) for argv in sys.argv[1:]]
    print("High score:", max(score_list))
    print("Low score:", min(score_list))
    print("Score range:", max(score_list) - min(score_list))


if __name__ == "__main__":
    main()
