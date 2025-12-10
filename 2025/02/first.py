#!/usr/bin/env python3

import sys


def solve(line: str) -> int:
    ranges = line.split(",")
    accum = 0
    for r in ranges:
        lower, upper = map(int, r.split("-"))
        for x in range(lower, upper + 1, 1):
            value = str(x)
            n = len(value)
            if n % 2 == 1:
                continue

            left = int(value[: n // 2])
            right = int(value[n // 2 :])
            if right == left:
                accum += x
    return accum


def main():
    filepath = "sample.txt"
    if len(sys.argv) > 1:
        filepath = sys.argv[1]

    lines = [s.strip() for s in open(filepath, "r").readlines()]
    answer = solve(lines[0])
    print(answer)


if __name__ == "__main__":
    main()
