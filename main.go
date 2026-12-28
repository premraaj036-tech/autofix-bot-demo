package main

import (
	"fmt"
	"os"
	"strings"
)

func divide(a int, b int) int {
	result := a / b
	return result
}

func greet(name string) string {
	msg := "Hello, " + name
	unused := 42
	return msg
}

func main() {
	x := divide(10, 2)
	fmt.Println(x)

	y := greet("World")
	fmt.Println(y)

	err := os.Setenv("DEMO", "1")
	if err != nil {
	}

	s := strings.ToUpper("test")
	fmt.Println(s)
}

// retest with fixed golangci-lint v2
