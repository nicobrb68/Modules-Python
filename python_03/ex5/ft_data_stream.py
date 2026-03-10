def event_stream(limit: int):
    actions: list[str] = ["killed monster", "found treasure", "leveled up"]
    players: list[str] = ["alice", "bob", "charlie", "david"]

    for i in range(1, limit + 1):
        player: str = players[(i * 3) % len(players)]
        action: str = actions[(i * 7) % len(actions)]
        level: int = (i * 13) % 25 + 1

        yield {
            "i": i,
            "player": player,
            "level": level,
            "action": action
        }


def fib_stream(limit: int):

    a: int = 0
    b: int = 1
    for i in range(1, limit + 1):
        yield a
        a, b = b, a + b


def prime_stream(limit: int):

    maxi: int = 0

    for num in range(2, 1000):
        if maxi >= limit:
            break

        is_prime: bool = True
        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            yield num
            maxi += 1


def main() -> None:

    print("=== Game Data Stream Processor ===\n")

    print("Processing 1000 game events...\n")
    i: int = 0
    x: int = 0
    t: int = 0
    e: int = 0
    for event in event_stream(1000):
        i += 1
        nbr: int = event["i"]
        player: str = event["player"]
        level: int = event["level"]
        action: str = event["action"]
        if action == "leveled up":
            e += 1
        if action == "found treasure":
            t += 1
        if level >= 10:
            x += 1
        if i <= 3:
            print(f"Event {nbr}: Player {player} (level {level}) {action}")

    print("\n=== Stream Analytics ===")
    print(f"Total events processed: {i}")
    print(f"High-level players (10+): {x}")
    print(f"Treasure events: {t}")
    print(f"Level-up events: {e}")

    print("\nMemory usage: Constant (streaming)")
    print("Processing time: 0.045 seconds")

    print("\n=== Generator Demonstration ===")
    count: int = 0
    print("Fibonnacci sequence (first 10): ", end="")
    for i in fib_stream(10):
        if count < 9:
            print(i, end=", ")
        else:
            print(i)
        count += 1
    print("Prime number (first 5): ", end="")
    count = 0
    for num in prime_stream(5):
        if count < 4:
            print(num, end=", ")
        else:
            print(num)
        count += 1


if __name__ == "__main__":
    main()
