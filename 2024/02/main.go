package main

import (
	"fmt"
	"os"
	"strconv"
	"strings"
)

func main() {
	args := os.Args
	_, args = shift(args)
	input, args := shift(args)

	raw, err := os.ReadFile(input)
	if err != nil {
		fmt.Fprintf(os.Stderr, "ERROR: Could not read file `%s`\n", input)
		return
	}

	lines := strings.Split(strings.TrimRight(string(raw), "\n"), "\n")
	levels := make([][]int, len(lines))

	for i := range lines {
		parts := strings.Split(lines[i], " ")
		levels[i] = make([]int, len(parts))
		for j, str := range parts {
			num, err := strconv.Atoi(str)
			if err != nil {
				return
			}
			levels[i][j] = num
		}
	}
	fmt.Printf("ANSWER: %d\n", solve(levels))
}

func solve(levels [][]int) int {
	safes := 0
outer:
	for _, level := range levels {
		unsafe := 0
		increasing := level[0] < level[1]
		d := abs(level[0] - level[1])
		if d < 1 || d > 3 {
			unsafe += 1
		}
		// If all levels are decreasing except first one (which we can remove) thats won't will work correct
		for i := 1; i < len(level)-1; i++ {
			diff := abs(level[i] - level[i+1])
			if level[i] < level[i+1] != increasing || diff < 1 || diff > 3 {
				if unsafe == 1 {
					continue outer
				} else {
					unsafe += 1
				}
			}
		}
		safes += 1
	}
	return safes
}

func abs(x int) int {
	if x < 0 {
		return -x
	}

	return x
}

func shift(arr []string) (string, []string) {
	if len(arr) == 0 {
		return "", nil
	}

	return arr[0], arr[1:]
}
