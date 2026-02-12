import sys


def score_analytics() -> None:
    print("=== Player Score Analytics ===")
    args = len(sys.argv)
    if args == 1:
        print("No scores provided, "
              "Usage: python3 ft_score_analytics.py <score1> <score2> ...")
        return
    try:
        score_list = []
        arg = 1
        while arg < args:
            try:
                score = int(sys.argv[arg])
                score_list += [score]
                arg += 1
            except ValueError:
                raise ValueError(sys.argv[arg])
        print("Proccesed scores:", score_list)
        print("Total Players:", args - 1)
        print("Total score:", sum(score_list))
        print("Average score:", sum(score_list) / len(score_list))
        print("High score:", max(score_list))
        print("Low score:", min(score_list))
        print("score range:", max(score_list) - min(score_list))
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    score_analytics()
