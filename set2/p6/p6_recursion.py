# Name: Diana C. Esguerra
# Section: IV - BSIT - B
# Activity: P6 - Recursion Toolkit
# Date: December 4, 2026


# Calculate factorial using recursion
def factorial(n):
    # Base case
    if n == 0 or n == 1:
        return 1

    # Recursive call
    return n * factorial(n - 1)


# Calculate the nth Fibonacci number
def fibonacci(n):
    # Base cases
    if n == 0:
        return 0
    if n == 1:
        return 1

    # Recursive call
    return fibonacci(n - 1) + fibonacci(n - 2)


# Calculate the sum of numbers from 1 to n
def sum_numbers(n):
    # Base case
    if n == 0:
        return 0

    # Recursive call
    return n + sum_numbers(n - 1)


# Search for an item using recursion
def search(items, target, index=0):
    # Base case
    if index >= len(items):
        return -1

    if items[index] == target:
        return index

    # Recursive call
    return search(items, target, index + 1)


# Main program
while True:
    print("\n===== RECURSION TOOLKIT =====")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Sum of Numbers")
    print("4. Recursive Search")
    print("5. Exit")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            n = int(input("Enter a non-negative number: "))

            if n < 0:
                print("Please enter a non-negative number.")
            else:
                print("Factorial:", factorial(n))

        elif choice == "2":
            n = int(input("Enter the number of terms: "))

            if n < 0:
                print("Please enter a non-negative number.")
            else:
                terms = [fibonacci(i) for i in range(n)]
                print("Fibonacci Sequence:", terms)

        elif choice == "3":
            n = int(input("Enter a non-negative number: "))

            if n < 0:
                print("Please enter a non-negative number.")
            else:
                print("Sum:", sum_numbers(n))

        elif choice == "4":
            items = input("Enter numbers separated by spaces: ").split()
            target = input("Enter the number to search: ")

            result = search(items, target)

            if result != -1:
                print("Item found at index:", result)
            else:
                print("Item not found.")

        elif choice == "5":
            print("Program closed. Thank you!")
            break

        else:
            print("Invalid choice. Please try again.")

    except ValueError:
        print("Invalid input. Please enter a valid number.")