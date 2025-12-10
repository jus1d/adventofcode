#!/usr/bin/env python3

import sys


def is_id_invalid(id: str) -> bool:
    divisors = []
    n = len(id)
    for i in range(1, n):
        if n % i == 0:
            divisors.append(i)

    for i, divisor in enumerate(divisors):
        parts = [int(id[i : i + divisor]) for i in range(0, len(id), divisor)]

        if len(parts) == 0:
            continue

        if all([parts[i] == parts[0] for i in range(len(parts))]):
            return True

    return False


def solve(line: str) -> int:
    ranges = line.split(",")
    accum = 0
    for r in ranges:
        lower, upper = map(int, r.split("-"))
        for x in range(lower, upper + 1, 1):
            id = str(x)

            if is_id_invalid(id):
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
