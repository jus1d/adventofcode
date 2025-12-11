#!/usr/bin/env python3

import sys


def power_on(bank: str) -> int:
    joltage = 0
    for i in range(len(bank)):
        for j in range(i + 1, len(bank)):
            x = int(bank[i] + bank[j])
            if x > joltage:
                joltage = x

    return joltage


def solve(banks: list[str]) -> int:
    joltage = 0
    for bank in banks:
        joltage += power_on(bank)

    return joltage


def main():
    filepath = "sample.txt"
    if len(sys.argv) > 1:
        filepath = sys.argv[1]

    lines = [s.strip() for s in open(filepath, "r").readlines()]
    answer = solve(lines)
    print(answer)


if __name__ == "__main__":
    main()
