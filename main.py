#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Prints exactly one office joke: one sentence, under 200 characters,
deterministic -- the same output on every run.
"""

JOKE = (
    "Our standup meeting is fifteen minutes of six people taking turns "
    "explaining why the thing they promised yesterday is still the thing "
    "they will do tomorrow -- and somehow that counts as progress."
)


def main() -> None:
    print(JOKE)


if __name__ == "__main__":
    main()
