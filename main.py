# Q3. Program as a Module (main program)
# Create a main program main.py that imports mymath and calls
# its functions based on the user's choice.


import mymath

while True:
    print("\n--- Math Menu ---")
    print("1. Factorial")
    print("2. Check Prime")
    print("3. Reverse a Number")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "4":
        print("Thank you!")
        break

    if choice not in ["1", "2", "3"]:
        print("Invalid choice, please try again")
        continue

    n = int(input("Enter a number: "))

    if n < 0:
        print("Please enter a positive number")
        continue

    if choice == "1":
        print("Factorial:", mymath.factorial(n))
    elif choice == "2":
        if mymath.is_prime(n):
            print(n, "is a prime number")
        else:
            print(n, "is not a prime number")
    elif choice == "3":
        print("Reversed number:", mymath.reverse_number(n))
