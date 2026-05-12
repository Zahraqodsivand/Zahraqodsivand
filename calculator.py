"""A simple command-line calculator project in Python."""

from __future__ import annotations


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Division by zero is not allowed.")
    return a / b


def power(a: float, b: float) -> float:
    return a**b


def menu() -> None:
    print("\n=== Python Calculator ===")
    print("1) Add")
    print("2) Subtract")
    print("3) Multiply")
    print("4) Divide")
    print("5) Power")
    print("0) Exit")


def read_number(prompt: str) -> float:
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("Invalid number. Please try again.")


def calculate(choice: str, a: float, b: float) -> float:
    operations = {
        "1": add,
        "2": subtract,
        "3": multiply,
        "4": divide,
        "5": power,
    }
    if choice not in operations:
        raise ValueError("Invalid menu option.")
    return operations[choice](a, b)


def main() -> None:
    while True:
        menu()
        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("Goodbye!")
            break

        if choice not in {"1", "2", "3", "4", "5"}:
            print("Invalid option. Please choose again.")
            continue

        first = read_number("Enter first number: ")
        second = read_number("Enter second number: ")

        try:
            result = calculate(choice, first, second)
            print(f"Result: {result}")
        except ValueError as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    main()
