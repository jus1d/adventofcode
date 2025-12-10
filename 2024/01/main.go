package main

import (
	"fmt"
	"os"
	"sort"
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

	var list1, list2 []int
	for _, line := range lines {
		parts := strings.Split(line, "   ")
		a, _ := strconv.Atoi(parts[0])
		b, _ := strconv.Atoi(parts[1])
		list1 = append(list1, a)
		list2 = append(list2, b)
	}

	fmt.Printf("ANSWER: %d\n", solvePart2(list1, list2))
}

func solvePart2(list1, list2 []int) int {
	frequency := make(map[int]int)

	for _, x := range list2 {
		_, ok := frequency[x]
		if !ok {
			frequency[x] = 1
		} else {
			frequency[x] += 1
		}
	}

	var accum int
	for _, x := range list1 {
		accum += x * frequency[x]
	}

	return accum
}

func solvePart1(list1, list2 []int) int {
	sort.Ints(list1)
	sort.Ints(list2)

	var accum int
	for i := range list1 {
		diff := list1[i] - list2[i]
		if diff < 0 {
			accum += -diff
		} else {
			accum += diff
		}
	}
	return accum
}

func shift(arr []string) (string, []string) {
	if len(arr) == 0 {
		return "", nil
	}

	return arr[0], arr[1:]
}
