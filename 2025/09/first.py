#!/usr/bin/env python3

import sys


class Point:
    x: int
    y: int

    def __init__(self: "Point", x: int, y: int):
        self.x = x
        self.y = y


def square(p1: Point, p2: Point) -> int:
    dx = abs(p1.x - p2.x) + 1
    dy = abs(p1.y - p2.y) + 1
    return dx * dy


def solve(lines: list[str]) -> int:
    points = []
    for line in lines:
        x, y = map(int, line.split(","))
        points.append(Point(x, y))

    n = len(points)
    max_square = 0
    for i in range(n):
        for j in range(i + 1, n):
            p1, p2 = points[i], points[j]
            max_square = max(max_square, square(p1, p2))

    return max_square


def main():
    filepath = "sample.txt"
    if len(sys.argv) > 1:
        filepath = sys.argv[1]

    lines = [s.strip() for s in open(filepath, "r").readlines()]
    answer = solve(lines)
    print(answer)


if __name__ == "__main__":
    main()
