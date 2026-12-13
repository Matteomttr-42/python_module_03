
import random
from typing import Generator


def gen_event() -> Generator[tuple[str, str], None, None]:
    player: list[str] = ["bob", "alice", "dylan", "charlie"]
    action: list[str] = [
        "run", "eat", "sleep", "grab", "move",
        "climb", "swim", "release"
    ]
    while True:
        index_p: int = random.randint(0, len(player) - 1)
        index_a: int = random.randint(0, len(action) - 1)
        yield player[index_p], action[index_a]


def consume_event(
    items: list[tuple[str, str]]
) -> Generator[tuple[str, str], None, None]:
    while True:
        if len(items) == 0:
            break
        index: int = random.randint(0, len(items) - 1)
        yield items.pop(index)


def main() -> None:
    print("=== Game Data Stream Processor ===\n")

    event: Generator[tuple[str, str], None, None] = gen_event()
    now: tuple[str, str] = ("", "")
    ten_lst: list[tuple[str, str]] = []
    items: tuple[str, str]

    for i in range(1000):
        now = next(event)
        print(f"Event {i}: Player {now[0]} did action {now[1]}")

    for i in range(10):
        now = next(event)
        ten_lst.append(now)

    print(f"Built list of 10 events: {ten_lst}")

    event_list: Generator[tuple[str, str], None, None] = (
        consume_event(ten_lst)
    )

    for i in range(len(ten_lst)):
        items = next(event_list)
        print(f"Got event from list: {items}")
        print(f"Remains in list: {ten_lst}")


if __name__ == "__main__":
    main()
