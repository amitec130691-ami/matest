"""A small, interactive command-line calculator."""


def calculate(first_number, operator, second_number):
    """Return the result of a basic arithmetic operation."""
    if operator == "+":
        return first_number + second_number
    if operator == "-":
        return first_number - second_number
    if operator == "*":
        return first_number * second_number
    if operator == "/":
        if second_number == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return first_number / second_number
    raise ValueError("Unsupported operator. Use +, -, *, or /.")


def main():
    print("Simple Calculator (enter q to quit)")

    while True:
        expression = input("Enter a calculation (e.g. 2 + 3): ").strip()
        if expression.lower() == "q":
            print("Goodbye!")
            return

        parts = expression.split()
        if len(parts) != 3:
            print("Please enter two numbers and an operator, separated by spaces.")
            continue

        first_text, operator, second_text = parts
        try:
            result = calculate(float(first_text), operator, float(second_text))
        except ValueError as error:
            print(f"Invalid calculation: {error}")
            continue
        except ZeroDivisionError as error:
            print(error)
            continue

        print(f"Result: {result:g}")


if __name__ == "__main__":
    main()
