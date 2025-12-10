#!/usr/bin/env python3

DIAL_SIZE = 100


def solve(lines: list[str]) -> int:
    dial = 50
    password = 0
    for line in lines:
        direction = line[0]
        value = int(line[1:])

        dial = rotate_dial(dial, direction, value)
        if dial == 0:
            password += 1
    return password


def rotate_dial(dial: int, direction: str, value: int) -> int:
    sign = 1
    if direction == "L":
        sign = -1

    dial = (dial + value * sign) % DIAL_SIZE
    if dial < 0:
        dial += DIAL_SIZE
    return dial


def main():
    lines = open("input.txt", "r").readlines()
    answer = solve(lines)
    print(answer)


if __name__ == "__main__":
    main()
