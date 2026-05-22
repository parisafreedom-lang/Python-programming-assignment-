# Simple Calculator
# This program performs basic arithmetic operations.

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b


print("=== Simple Calculator ===")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = input("Choose operation: ")

first_number = float(input("Enter first number: "))
second_number = float(input("Enter second number: "))

if choice == "1":
    result = add(first_number, second_number)
    print("Result =", result)
elif choice == "2":
    result = subtract(first_number, second_number)
    print("Result =", result)
elif choice == "3":
    result = multiply(first_number, second_number)
    print("Result =", result)
elif choice == "4":
    result = divide(first_number, second_number)
    print("Result =", result)
else:
    print("Invalid operation selected.")
