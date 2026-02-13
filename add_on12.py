

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b


def calculator_menu():
    print("\n--- Calculator ---")
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    print("1. Add\n2. Subtract\n3. Multiply\n4. Divide")
    choice = input("Choose operation: ")

    if choice == '1':
        print("Result:", add(a, b))
    elif choice == '2':
        print("Result:", subtract(a, b))
    elif choice == '3':
        print("Result:", multiply(a, b))
    elif choice == '4':
        print("Result:", divide(a, b))
    else:
        print("Invalid choice")



def string_length(s):
    return len(s)

def string_reverse(s):
    return s[::-1]

def string_upper(s):
    return s.upper()

def string_menu():
    print("\n--- String Operations ---")
    s = input("Enter a string: ")

    print("1. Length\n2. Reverse\n3. Convert to Uppercase")
    choice = input("Choose option: ")

    if choice == '1':
        print("Length:", string_length(s))
    elif choice == '2':
        print("Reversed:", string_reverse(s))
    elif choice == '3':
        print("Uppercase:", string_upper(s))
    else:
        print("Invalid choice")




def is_even(n):
    return n % 2 == 0

def factorial(n):
    if n < 0:
        return "Not defined"
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

def number_menu():
    print("\n--- Number Utilities ---")
    n = int(input("Enter a number: "))

    print("1. Check Even/Odd\n2. Factorial")
    choice = input("Choose option: ")

    if choice == '1':
        if is_even(n):
            print("Number is Even")
        else:
            print("Number is Odd")
    elif choice == '2':
        print("Factorial:", factorial(n))
    else:
        print("Invalid choice")


while True:
    print("\n====== MAIN MENU ======")
    print("1. Calculator")
    print("2. String Operations")
    print("3. Number Utilities")
    print("4. Exit")

    choice = input("Select an option: ")

    if choice == '1':
        calculator_menu()
    elif choice == '2':
        string_menu()
    elif choice == '3':
        number_menu()   
    elif choice == '4':
        print("Program Ended  ")
        break
    else:
        print("Invalid choice. Try again.")
