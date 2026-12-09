import sys


def main() -> None:
    print("=== Player Score Analytics ===")
    i: int = 1
    argc: int = len(sys.argv)
    scores: list[int] = []
    while i < argc:
        try:
            score: int = int(sys.argv[i])
            scores.append(score)
        except ValueError:
            print(f"Invalid parameter: '{sys.argv[i]}'")
        i += 1
    if len(scores) == 0:
        print(
            "No scores provided. Usage: python3 "
            "ft_score_analytics.py <score1> <score2> ..."
        )
        return
    print(f"Scores processed: {scores}")
    print(f"Total players: {len(scores)}")
    total: int = sum(scores)
    print(f"Total score: {total}")
    print(f"Average score: {total / len(scores)}")
    print(f"High score: {max(scores)}")
    print(f"Low score: {min(scores)}")
    print(f"Score range: {max(scores) - min(scores)}")


if __name__ == "__main__":
    main()
