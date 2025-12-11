#!/usr/bin/env python3

import sys


def calculate_adjacent_rolls(grid: list[str], cx: int, cy: int) -> int:
    n = len(grid)
    m = len(grid[0])
    rolls = 0

    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            if dx == dy and dx == 0:
                continue

            x = cx + dx
            y = cy + dy
            if x < 0 or y < 0 or x >= m or y >= n:
                continue

            if grid[y][x] == "@":
                rolls += 1

    return rolls


def solve(grid: list[str]) -> int:
    n = len(grid)
    m = len(grid[0])
    accessable = 0
    for y in range(n):
        for x in range(m):
            if grid[y][x] != "@":
                continue

            rolls = calculate_adjacent_rolls(grid, x, y)
            if rolls < 4:
                accessable += 1

    return accessable


def main():
    filepath = "sample.txt"
    if len(sys.argv) > 1:
        filepath = sys.argv[1]

    lines = [s.strip() for s in open(filepath, "r").readlines()]
    answer = solve(lines)
    print(answer)


if __name__ == "__main__":
    main()
