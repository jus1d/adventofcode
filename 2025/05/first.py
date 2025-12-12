#!/usr/bin/env python3

import sys


def parse_ranges(lines: list[str]) -> list[tuple[int, int]]:
    ranges = []
    for line in lines:
        if line == "":
            return ranges
        if "-" in line:
            lower, upper = map(int, line.split("-"))
            ranges.append((lower, upper))

    return ranges


def parse_ids(lines: list[str]) -> list[int]:
    ids = []
    for line in lines:
        if "-" in line or line == "":
            continue
        ids.append(int(line))
    return ids


def solve(lines: list[str]) -> int:
    ranges = parse_ranges(lines)
    ids = parse_ids(lines)

    fresh_count = 0
    for id in ids:
        for range in ranges:
            if range[0] <= id and range[1] >= id:
                fresh_count += 1
                break
    return fresh_count


def main():
    filepath = "sample.txt"
    if len(sys.argv) > 1:
        filepath = sys.argv[1]

    lines = [s.strip() for s in open(filepath, "r").readlines()]
    answer = solve(lines)
    print(answer)


if __name__ == "__main__":
    main()
