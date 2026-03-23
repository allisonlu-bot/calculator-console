def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Error: Division by zero is not allowed.")
    return a / b

def main():
    print("=== Console Calculator ===")
    print("Supported operators: +, -, *, /")
    print("Type 'q' to quit.\n")

    while True:
        try:
            first = input("Enter first number (or 'q' to quit): ").strip()
            if first.lower() == 'q':
                print("Goodbye!")
                break

            operator = input("Enter operator (+, -, *, /): ").strip()
            if operator not in ('+', '-', '*', '/'):
                print(f"Invalid operator '{operator}'. Please use +, -, *, /\n")
                continue

            second = input("Enter second number: ").strip()

            a = float(first)
            b = float(second)

            if operator == '+':
                result = add(a, b)
            elif operator == '-':
                result = subtract(a, b)
            elif operator == '*':
                result = multiply(a, b)
            elif operator == '/':
                result = divide(a, b)

            # Display result — use int formatting if result is a whole number
            if result == int(result):
                print(f"Result: {a} {operator} {b} = {int(result)}\n")
            else:
                print(f"Result: {a} {operator} {b} = {result}\n")

        except ValueError as e:
            print(f"{e}\n")

if __name__ == "__main__":
    main()
