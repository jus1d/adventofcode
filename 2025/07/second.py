#!/usr/bin/env python3

import sys


def solve(lines: list[str]) -> int:
    beams = [0] * len(lines[0])
    for line in lines[::2]:
        for i in range(len(line)):
            ch = line[i]
            if ch == "S":
                beams[i] += 1
            elif ch == "^":
                previous = beams[i]
                beams[i] = 0
                beams[i - 1] += previous
                beams[i + 1] += previous

    return sum(beams)


def main():
    filepath = "sample.txt"
    if len(sys.argv) > 1:
        filepath = sys.argv[1]

    lines = [s.strip() for s in open(filepath, "r").readlines()]
    answer = solve(lines)
    print(answer)


if __name__ == "__main__":
    main()
