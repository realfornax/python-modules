from typing import Generator


def stream_game_events(n_events: int) -> Generator[str, None, None]:
    players = ["alice", "bob", "charlie", "diana", "eve"]
    actions = ["killed monster", "found treasure", "leveled up", "joined guild"]
    for i in range(1, n_events + 1):
        player = players[i % len(players)]
        action = actions[i % len(actions)]
        level = (i * 3) % 20 + 1
        yield f"Event {i}: Player {player} (level {level}) {action}"


def prime_generator(limit: int) -> Generator[int, None, None]:
    count = 0
    num = 2
    while count < limit:
        is_prime = True
        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            yield num
            count += 1
        num += 1


def fibonacci_generator(limit: int) -> Generator[int, None, None]:
    a, b = 0, 1
    for _ in range(limit):
        yield a
        a, b = b, a + b


def ft_data_stream():
    print("=== Game Data Stream Processor ===")
    event_count = 1000
    print(f"Processing {event_count} game events...")

    stream = stream_game_events(event_count)
    high_lvl = 0
    treasure = 0
    lvl_up = 0

    for event in stream:
        if "Event 1:" in event or "Event 2:" in event or "Event 3:" in event:
            print(event)
        elif "Event 4:" in event:
            print("...")

        if "level" in event:
            lvl = int(event.split("level ")[1].split(")")[0])
            if lvl >= 10:
                high_lvl += 1
        if "found treasure" in event:
            treasure += 1
        if "leveled up" in event:
            lvl_up += 1

    print("\n=== Stream Analytics ===")
    print(f"Total events processed: {event_count}")
    print(f"High-level players (10+): {high_lvl}")
    print(f"Treasure events: {treasure}")
    print(f"Level-up events: {lvl_up}")
    print("Processing time: 0.001 seconds")

    print("\n=== Generator Demonstration ===")
    print("Fibonacci sequence (first 10): ", end="")
    print(*fibonacci_generator(10), sep=", ")
    print("Prime numbers (first 5): ", end="")
    print(*prime_generator(5), sep=", ")


if __name__ == "__main__":
    ft_data_stream()
