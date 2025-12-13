#!/usr/bin/env python3

import sys


def solve(lines: list[str]) -> int:
    dataset: list[list[int]] = [
        [] for _ in filter(lambda x: x != "", lines[0].split(" "))
    ]
    operations = []

    for i in range(len(lines)):
        tokens = list(filter(lambda x: x != "", [token for token in lines[i].split()]))
        if tokens[0] in "+*":
            for token in tokens:
                operations.append(token)
            continue
        xs = [int(x) for x in lines[i].split()]
        for j in range(len(xs)):
            dataset[j].append(xs[j])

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

    lines = [s.strip() for s in open(filepath, "r").readlines()]
    answer = solve(lines)
    print(answer)


if __name__ == "__main__":
    main()
