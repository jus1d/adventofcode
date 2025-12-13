#!/usr/bin/env python3

import sys


def solve(lines: list[str]) -> int:
    return 0


def main():
    filepath = "sample.txt"
    if len(sys.argv) > 1:
        filepath = sys.argv[1]

    lines = open(filepath, "r").readlines()
    answer = solve(lines)
    print(answer)


if __name__ == "__main__":
    main()
