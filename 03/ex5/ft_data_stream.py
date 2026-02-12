from typing import Generator


def stream_generator(n_events: int) -> Generator[str, None, None]:
    players = [
        {
            'name': 'alice',
            "level": 4
        }, 
        {
            'name': 'bob',
            'level': 7
        }, 
        {
            'name': 'charlie',
            'level': 10
        }, 
        {
            'name': 'diana',
            'level': 6
        }, 
        {
            'name': 'eve',
            'level': 8
        }
    ]
    actions = [
        "killed monster", "found treasure", "leveled up", "joined guild"
        ]
    player_iter = iter(players)
    action_iter = iter(actions)
    for i in range(1, n_events + 1):
        try:
            player = next(player_iter)
        except StopIteration:
            player_iter = iter(players)
            player = next(player_iter)
        try:
            action = next(action_iter)
        except StopIteration:
            action_iter = iter(actions)
            action = next(action_iter)
        yield (
            f"Event {i}: Player {player} "
            f"(level {}) "
            f"{action}"
        )


def prime_generator(limit: int) -> Generator[int, None, None]:
    count = 0
    number = 2
    while count < limit:
        is_prime = True
        for i in range(2, number):
            if number % i == 0:
                is_prime = False
                break
        if is_prime:
            yield number
            count += 1
        number += 1


def fibonacci_generator(limit: int) -> Generator[int, None, None]:
    a, b = 0, 1
    for _ in range(limit):
        yield a
        a, b = b, a + b


def stream_processor(stream: Generator[str, None, None]) -> None:
    high_level = 0
    treasure = 0
    level_up = 0
    i = 0
    for event in stream:
        if i < 3:
            print(event)
        elif i == 3:
            print("...")
        if "level" in event:
            event_split = event.split("level ")
            if len(event_split) > 1:
                level_str = event_split[1].split(")")[0]
                if int(level_str) >= 10:
                    high_level += 1
        if "found treasure" in event:
            treasure += 1
        elif "leveled up" in event:
            level_up += 1
        i += 1
    print("\n=== Stream Analytics ===")
    print(f"Total events processed: {i}")
    print(f"High-level players (10+): {high_level}")
    print(f"Treasure events: {treasure}")
    print(f"Level-up events: {level_up}")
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
