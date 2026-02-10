import sys

if __name__ == "__main__":
    print("=== Player Score Analytics ===")
    args = len(sys.argv)
    if args == 1:
        print(f"No scores provided. Usage: python3 "
              f"{sys.argv[0]} <score1> <score2> ..")
        print()
    elif args >= 2:
        try:
            score_list = []
            arg = 1
            while arg < args:
                try:
                    score = int(sys.argv[arg])
                    score_list.append(score)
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
            print(f"oops, I typed {e} instead of ’1000’")
        print()
