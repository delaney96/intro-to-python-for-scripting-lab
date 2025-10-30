#!/usr/bin/env python3
import sys

def get_number(prompt):
    try:
        return float(input(prompt).strip())
    except ValueError:
        print("Invalid number entered.")
        sys.exit(1)

def main():
    a = get_number("Enter the first number: ")
    b = get_number("Enter the second number: ")
    op = input("Enter an operator (+, -, *, /): ").strip()

    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "*":
        result = a * b
    elif op == "/":
        if b == 0:
            print("Error: Division by zero.")
            sys.exit(1)
        result = a / b
    else:
        print("Unknown operator. Use one of: +, -, *, /")
        sys.exit(1)

    print(f"Result: {result}")

if __name__ == "__main__":
    main()