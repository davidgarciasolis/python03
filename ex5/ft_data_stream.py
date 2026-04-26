#!/usr/bin/python3
import random
from typing import Generator


def gen_event() -> Generator[tuple[str, str], None, None]:
    players = ["bob", "alice", "dylan", "charlie"]
    actions = ["run", "eat", "sleep", "grab", "move",
               "climb", "swim", "release", "use"]
    while True:
        yield (random.choice(players), random.choice(actions))


def consume_event(
        list_event: list[tuple[str, str]]
        ) -> Generator[tuple[str, str], None, None]:
    while list_event:
        indice = random.randrange(len(list_event))
        yield list_event.pop(indice)


def main() -> None:
    list_event = list()

    print("=== Game Data Stream Processor ===")
    generador_event = gen_event()
    for i in range(1000):
        next_event = next(generador_event)
        print(f"Event {i}: "
              f"Player {next_event[0]} "
              f"did acticion {next_event[1]}")
    for i in range(10):
        list_event.append(next(generador_event))
    print(f"Built list of 10 events: {list_event}")
    for event in consume_event(list_event):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {list_event}")


if __name__ == "__main__":
    main()
