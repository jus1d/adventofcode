#!/usr/bin/env python3

import sys

DIAL_SIZE = 100


def solve(lines: list[str]) -> int:
    dial = 50
    password = 0
    for line in lines:
        direction = line[0]
        value = int(line[1:])

        dial, clicks = rotate_dial(dial, direction, value)
        password += clicks
    return password


def rotate_dial(dial: int, direction: str, value: int) -> tuple[int, int]:
    clicks = 0
    for _ in range(value):
        dial += 1 if direction == "R" else -1
        dial %= DIAL_SIZE
        if dial < 0:
            dial += DIAL_SIZE
        clicks += dial == 0

    return (dial, clicks)


def main():
    filepath = "sample.txt"
    if len(sys.argv) > 1:
        filepath = sys.argv[1]

    lines = open(filepath, "r").readlines()
    answer = solve(lines)
    print(answer)


if __name__ == "__main__":
    main()
    # dial, clicks = rotate_dial(50, "R", 1050)
    # print(f"{dial=}, {clicks=}")
