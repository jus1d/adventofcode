#!/usr/bin/env python3

import sys


# By a given range [lower, upper] (inclusively),
# find and return index of a maximum integer value in bank
def find_index_of_maximum_in_range(bank: list[int], lower: int, upper: int) -> int:
    max_value = bank[lower]
    max_index = lower

    for i in range(lower + 1, upper + 1):
        if bank[i] > max_value:
            max_value = bank[i]
            max_index = i

    return max_index


def power_on(bank: list[int]) -> int:
    indexes = []
    n = len(bank)
    for i in range(12):
        indexes.append(n - 12 + i)

    left = 0
    for i in range(len(indexes)):
        right = indexes[i]
        left = find_index_of_maximum_in_range(bank, left, right)
        indexes[i] = left
        left += 1

    joltage = ""
    for i in indexes:
        joltage += str(bank[i])
    return int(joltage)


def solve(banks: list[str]) -> int:
    joltage = 0
    for bank in banks:
        joltage += power_on([int(x) for x in bank])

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
