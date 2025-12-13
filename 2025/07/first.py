#!/usr/bin/env python3

import sys


def solve(lines: list[str]) -> int:
    beams = set()
    count = 0
    for i in range(0, len(lines), 2):
        line = lines[i]
        for j in range(len(line)):
            ch = line[j]
            if ch == "S":
                beams.add(j)
                break
            if ch == "^" and j in beams:
                beams.remove(j)
                beams.add(j - 1)
                beams.add(j + 1)
                count += 1

    return count


def main():
    filepath = "sample.txt"
    if len(sys.argv) > 1:
        filepath = sys.argv[1]

    lines = [s.strip() for s in open(filepath, "r").readlines()]
    answer = solve(lines)
    print(answer)


if __name__ == "__main__":
    main()
