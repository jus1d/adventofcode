#!/usr/bin/env python3

import sys


class Point:
    x: int
    y: int
    z: int

    def __init__(self: "Point", x: int, y: int, z: int):
        self.x = x
        self.y = y
        self.z = z

    def __repr__(self: "Point"):
        return self.__str__()

    def __str__(self: "Point"):
        return f"({self.x}, {self.y}, {self.z})"


def parse_points(lines: list[str]) -> list[Point]:
    points = []

    for line in lines:
        x, y, z = map(int, line.split(","))
        points.append(Point(x, y, z))

    return points


def solve(lines: list[str]) -> int:
    points = parse_points(lines)

    print("--- Sorted points ---")
    print(points)

    return 0


def main():
    filepath = "sample.txt"
    if len(sys.argv) > 1:
        filepath = sys.argv[1]

    lines = [s.strip() for s in open(filepath, "r").readlines()]
    answer = solve(lines)
    print(answer)


if __name__ == "__main__":
    main()
