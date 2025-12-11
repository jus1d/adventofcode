#!/usr/bin/env python3

import sys


def calculate_adjacent_rolls(grid: list[str], crow: int, ccol: int) -> int:
    rows = len(grid)
    cols = len(grid[0])
    rolls = 0

    for drow in [-1, 0, 1]:
        for dcol in [-1, 0, 1]:
            if drow == dcol and drow == 0:
                continue

            row = crow + drow
            col = ccol + dcol
            if row < 0 or col < 0 or row >= rows or col >= cols:
                continue

            if grid[row][col] == "@":
                rolls += 1

    return rolls


def solve(grid: list[str]) -> int:
    rows = len(grid)
    cols = len(grid[0])
    removed = 0
    changed = True
    while changed:
        changed = False
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] != "@":
                    continue

                rolls = calculate_adjacent_rolls(grid, row, col)
                if rolls < 4:
                    changed = True
                    removed += 1
                    grid[row] = grid[row][:col] + "x" + grid[row][col + 1 :]
    return removed


def main():
    filepath = "sample.txt"
    if len(sys.argv) > 1:
        filepath = sys.argv[1]

    lines = [s.strip() for s in open(filepath, "r").readlines()]
    answer = solve(lines)
    print(answer)


if __name__ == "__main__":
    main()
