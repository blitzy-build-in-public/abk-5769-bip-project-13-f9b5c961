"""Read two numbers and print their sum, difference, product and quotient."""


def read_number(prompt):
    """Convert one typed line into a number."""
    text = input(prompt).strip()
    # int() is tried before float() so an integral operand stays an int and
    # 5 + 3 prints 8 rather than 8.0; only a non-integral token uses float().
    try:
        return int(text)
    except ValueError:
        if text.lstrip("+-").replace("_", "").isdigit():
            raise
        return float(text)


def add(a, b):
    """Return the sum of the two numbers."""
    return a + b


def subtract(a, b):
    """Return the first number minus the second number."""
    return a - b


def multiply(a, b):
    """Return the product of the two numbers."""
    return a * b


def divide(a, b):
    """Return the first number divided by the second number."""
    # The divisor is tested because / raises ZeroDivisionError for zero;
    # main() reports it as one readable line instead of a traceback.
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a / b


def main():
    """Read two numbers, print the four results and return the exit status."""
    # Both reads share one try so a bad or missing line reports a single
    # message and exit status 1 instead of a traceback.
    try:
        first = read_number("Enter the first number: ")
        second = read_number("Enter the second number: ")
    except (ValueError, EOFError, RuntimeError, OSError):
        print("Error: please enter two valid numbers.")
        return 1

    # Every result line is guarded on its own, so a result too large to show
    # reports that instead of the value and the other three lines still print.
    try:
        print(f"Add: {add(first, second)}")
    except OverflowError:
        print("Add: result too large for a float")
    except ValueError:
        print("Add: result too large to print")
    try:
        print(f"Subtract: {subtract(first, second)}")
    except OverflowError:
        print("Subtract: result too large for a float")
    except ValueError:
        print("Subtract: result too large to print")
    try:
        print(f"Multiply: {multiply(first, second)}")
    except OverflowError:
        print("Multiply: result too large for a float")
    except ValueError:
        print("Multiply: result too large to print")
    try:
        print(f"Divide: {divide(first, second)}")
    except ZeroDivisionError:
        print("Divide: cannot divide by zero")
    except OverflowError:
        print("Divide: result too large for a float")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
