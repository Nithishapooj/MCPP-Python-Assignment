# Q1. Simple Calculator
# Display a menu with options: 1-Add, 2-Subtract, 3-Multiply,
# 4-Divide, 5-Exit. Read two numbers from the user and perform
# the chosen operation. Write a separate function for each
# operation. Handle division by zero with a suitable message.
# Repeat the menu until the user selects Exit.


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error! Cannot divide by zero"
    return a / b


while True:
    print("\n--- Simple Calculator ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "5":
        print("Thank you!")
        break

    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice, please try again")
        continue

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == "1":
        print("Result:", add(num1, num2))
    elif choice == "2":
        print("Result:", subtract(num1, num2))
    elif choice == "3":
        print("Result:", multiply(num1, num2))
    elif choice == "4":
        print("Result:", divide(num1, num2))
