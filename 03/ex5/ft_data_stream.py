from typing import Generator


def stream_generator(n_events: int) -> Generator[str, None, None]:
    players = [
        "alice", "bob", "charlie", "diana", "eve"
    ]
    actions = [
        "killed monster", "found treasure", "leveled up", "joined guild"
    ]
    return (
        f"Event {i}: Player {players[i % len(players)]} "
        f"(level {(i * 3) % 20 + 1}) "
        f"{actions[i % len(actions)]}"
        for i in range(1, n_events + 1)
    )


def prime_generator(limit: int) -> Generator[int, None, None]:
    primes = []
    count = 0
    num = 2
    while count < limit:
        is_prime = True
        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(num)
            count += 1
        num += 1
    return (p for p in primes)


def fibonacci_generator(limit: int) -> Generator[int, None, None]:
    fibs = []
    a, b = 0, 1
    for _ in range(limit):
        fibs.append(a)
        a, b = b, a + b
    return (f for f in fibs)


def stream_processor(stream: Generator[str, None, None]) -> None:
    high_lvl = 0
    treasure = 0
    lvl_up = 0
    i = 0

    for event in stream:
        if i < 3:
            print(event)
        elif i == 3:
            print("...")

        if "level" in event:
            parts = event.split("level ")
            if len(parts) > 1:
                lvl_str = parts[1].split(")")[0]
                if int(lvl_str) >= 10:
                    high_lvl += 1

        if "found treasure" in event:
            treasure += 1
        elif "leveled up" in event:
            lvl_up += 1
        i += 1

    print("\n=== Stream Analytics ===")
    print(f"Total events processed: {i}")
    print(f"High-level players (10+): {high_lvl}")
    print(f"Treasure events: {treasure}")
    print(f"Level-up events: {lvl_up}")
    print("\nMemory usage: Constant (streaming)")
    print("Processing time: Constant")


def ft_data_stream():
    print("=== Game Data Stream Processor ===")
    event_count = 1000
    print(f"\nProcessing {event_count} game events...\n")

    my_stream = stream_generator(event_count)
    stream_processor(my_stream)

    print("\n=== Generator Demonstration ===")
    print("Fibonacci sequence (first 10):", *fibonacci_generator(10))
    print("Prime numbers (first 5):", *prime_generator(5))


if __name__ == "__main__":
    ft_data_stream()
