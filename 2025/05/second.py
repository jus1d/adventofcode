#!/usr/bin/env python3

import sys

Range = tuple[int, int]


def merge_ranges(ranges: list[Range]) -> list[Range]:
    while len(ranges) > 1:
        initial = len(ranges)
        i = 0
        while i < len(ranges):
            j = i + 1
            while j < len(ranges):
                a = ranges[i]
                b = ranges[j]
                if is_overlap(a, b):
                    ranges.pop(j)
                    ranges.pop(i)
                    ranges.append(merge_two_ranges(a, b))
                j += 1
            i += 1
        if len(ranges) == initial:
            return ranges
    return ranges


def is_overlap(a: Range, b: Range) -> bool:
    if a[0] > b[0]:
        a, b = b, a

    if b[0] - a[1] == 1:
        return True

    return a[1] >= b[0]


def merge_two_ranges(a: Range, b: Range) -> Range:
    return (min(a[0], b[0]), max(a[1], b[1]))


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
    ranges = merge_ranges(ranges)

    fresh_count = 0
    for range in ranges:
        fresh_count += range[1] - range[0] + 1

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
