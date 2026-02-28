"""
╔══════════════════════════════════════════╗
║         SIMPLE CALCULATOR                ║
║         CodSoft - Python Task            ║
╚══════════════════════════════════════════╝

A simple calculator with basic arithmetic operations.
Prompts the user to input two numbers and an operation choice.
Performs the calculation and displays the result.
"""


def get_number(prompt):
    """Prompt the user until a valid number is entered."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  ⚠  Invalid input. Please enter a valid number.\n")


def get_operation():
    """Display the operation menu and return the user's choice."""
    print("\n┌──────────────────────────────┐")
    print("│      Choose an Operation     │")
    print("├──────────────────────────────┤")
    print("│   1.  Addition       (+)     │")
    print("│   2.  Subtraction    (-)     │")
    print("│   3.  Multiplication (×)     │")
    print("│   4.  Division       (÷)     │")
    print("└──────────────────────────────┘")

    while True:
        choice = input("  Enter your choice (1/2/3/4): ").strip()
        if choice in ('1', '2', '3', '4'):
            return choice
        print("  ⚠  Invalid choice. Please enter 1, 2, 3, or 4.\n")


def calculate(num1, num2, operation):
    """Perform the arithmetic operation and return (result, symbol)."""
    if operation == '1':
        return num1 + num2, '+'
    elif operation == '2':
        return num1 - num2, '-'
    elif operation == '3':
        return num1 * num2, '×'
    elif operation == '4':
        if num2 == 0:
            return None, '÷'
        return num1 / num2, '÷'


def format_number(num):
    """Display integers without decimal point, floats with up to 4 decimals."""
    if num == int(num):
        return str(int(num))
    return f"{num:.4f}".rstrip('0').rstrip('.')


def main():
    """Main loop of the calculator."""
    print("\n" + "=" * 42)
    print("       ⚡  SIMPLE CALCULATOR  ⚡")
    print("=" * 42)

    while True:
        # --- Get inputs ---
        print("\n" + "─" * 42)
        num1 = get_number("  Enter the first number  : ")
        num2 = get_number("  Enter the second number : ")

        # --- Get operation ---
        operation = get_operation()

        # --- Calculate ---
        result, symbol = calculate(num1, num2, operation)

        # --- Display result ---
        print("\n  ┌─────────────── RESULT ───────────────┐")
        if result is None:
            print("  │  ⚠  Error: Cannot divide by zero!   │")
        else:
            expression = f"  {format_number(num1)} {symbol} {format_number(num2)} = {format_number(result)}"
            print(f"  │  {expression:<37} │")
        print("  └───────────────────────────────────────┘")

        # --- Continue? ---
        print("\n  Do you want to perform another calculation?")
        again = input("  Enter 'y' for Yes or any key to Exit: ").strip().lower()
        if again != 'y':
            print("\n" + "=" * 42)
            print("    Thank you for using the Calculator!")
            print("=" * 42 + "\n")
            break


if __name__ == "__main__":
    main()
