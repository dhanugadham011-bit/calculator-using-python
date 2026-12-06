def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x / y

def calculator():
    print("--- Simple Python Calculator ---")
    print("Operations: + | - | * | /")
    print("Type 'q' to quit\n")

    while True:
        choice = input("Enter operation (+, -, *, /) or 'q': ").strip()

        if choice.lower() == 'q':
            print("Exiting calculator. Goodbye!")
            break

        if choice not in ('+', '-', '*', '/'):
            print("Invalid operation. Please try again.\n")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter numeric values.\n")
            continue

        if choice == '+':
            print(f"Result: {num1} + {num2} = {add(num1, num2)}\n")
        elif choice == '-':
            print(f"Result: {num1} - {num2} = {subtract(num1, num2)}\n")
        elif choice == '*':
            print(f"Result: {num1} * {num2} = {multiply(num1, num2)}\n")
        elif choice == '/':
            print(f"Result: {num1} / {num2} = {divide(num1, num2)}\n")

if __name__ == "__main__":
    calculator()