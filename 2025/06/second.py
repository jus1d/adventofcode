#!/usr/bin/env python3

import sys


def normalize_lines(lines: list[str]) -> list[str]:
    lines = [line[:-1] for line in lines]  # remove \n

    max_length = len(lines[0])
    for line in lines:
        max_length = max(max_length, len(line))

    for i in range(len(lines)):
        for _ in range(len(lines[i]), max_length):
            lines[i] += " "

    return lines


def parse_operations(line: str) -> list[str]:
    return list(filter(lambda x: x != "", [token for token in line.split()]))


def parse_dataset(lines: list[str]) -> list[list[int]]:
    lines = normalize_lines(lines)

    dataset: list[list[int]] = [
        [] for _ in filter(lambda x: x != "", lines[0].split(" "))
    ]

    cols = len(lines[0])
    rows = len(lines)

    dataset_index = 0
    for col in range(cols):
        buf = ""
        inc_dataset_index = True
        for row in range(rows):
            ch = lines[row][col]
            if ch.isdigit():
                inc_dataset_index = False
                buf += ch

        if len(buf) > 0:
            dataset[dataset_index].append(int(buf))

        if inc_dataset_index:
            dataset_index += 1

    return dataset


def solve(lines: list[str]) -> int:
    operations = parse_operations(lines[-1])
    lines = lines[:-1]
    dataset = parse_dataset(lines)

    accum = 0
    for i in range(len(dataset)):
        xs = dataset[i]
        operation = operations[i]
        result = 0 if operation == "+" else 1
        for x in xs:
            if operation == "+":
                result += x
            elif operation == "*":
                result *= x
            else:
                assert False, "Unknown operation"
        accum += result

    return accum


def main():
    filepath = "sample.txt"
    if len(sys.argv) > 1:
        filepath = sys.argv[1]

    lines = [s for s in open(filepath, "r").readlines()]
    answer = solve(lines)
    print(answer)


if __name__ == "__main__":
    main()
