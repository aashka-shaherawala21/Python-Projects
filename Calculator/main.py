def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def exponent(a, b):
    """Return a raised to the power of b."""
    return a ** b


def nth_root(value, n):
    """Return the n-th root of 'value'."""
    return value ** (1 / n)


def subtract(a, b):
    """Return the difference of two numbers."""
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b


def divide(a, b):
    """Return the division result of a by b."""
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b


operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
    "^": exponent,
    "√": nth_root
}


def calculator():
    """Main calculator function handling user input and operations."""
    print("Welcome to the Python Calculator!")

    while True:
        # Get first number safely
        try:
            num1 = float(input("Enter the first number: "))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        print("\nAvailable operations:")
        for symbol in operations:
            print(symbol)

        operation_symbol = input("Pick an operation: ")

        if operation_symbol not in operations:
            print("Invalid operation. Please choose from the list.")
            continue

        # Get second number safely
        try:
            num2 = float(input("Enter the second number: "))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        calculation_function = operations[operation_symbol]

        # Correct nth-root result representation
        if operation_symbol == "√":
            result = calculation_function(num1, num2)
            print(f"{num1} √ {num2} = {result}")
        else:
            result = calculation_function(num1, num2)
            print(f"{num1} {operation_symbol} {num2} = {result}")

        # Ask if user wants another calculation
        again = input("\nPress 'y' to continue or 'n' to exit: ").lower()
        if again != "y":
            print("Goodbye!")
            break


calculator()
