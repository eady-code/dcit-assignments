def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return None
    return round(a / b, 2)

def modulus(a, b):
    if b == 0:
        return None
    return a % b

def exponentiate(a, b):
    return a ** b

def get_numbers():
    try:
        a = float(input("Enter first number : "))
        b = float(input("Enter second number: "))
        return a, b
    except ValueError:
        print("Error: Please enter valid numbers.")
        return None

def format_number(value):
    if value == int(value):
        return str(int(value))
    return str(value)

def show_menu():
    print()
    print("============================")
    print("      SIMPLE CALCULATOR")
    print("============================")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Exponentiation")
    print("7. Quit")

while True:
    show_menu()
    choice = input("Select an operation (1-7): ").strip()

    if choice == "7":
        print("Goodbye!")
        break

    if choice not in ["1", "2", "3", "4", "5", "6"]:
        print("Invalid choice. Please select a number between 1 and 7.")
        continue

    numbers = get_numbers()
    if numbers is not None:
        a, b = numbers
        if choice == "1":
            print(f"Result: {format_number(a)} + {format_number(b)} = {format_number(add(a, b))}")
        elif choice == "2":
            print(f"Result: {format_number(a)} - {format_number(b)} = {format_number(subtract(a, b))}")
        elif choice == "3":
            print(f"Result: {format_number(a)} * {format_number(b)} = {format_number(multiply(a, b))}")
        elif choice == "4":
            result = divide(a, b)
            if result is None:
                print("Error: Division by zero is undefined.")
            else:
                print(f"Result: {format_number(a)} / {format_number(b)} = {format_number(result)}")
        elif choice == "5":
            result = modulus(a, b)
            if result is None:
                print("Error: Modulus by zero is undefined.")
            else:
                print(f"Result: {format_number(a)} % {format_number(b)} = {format_number(result)}")
        elif choice == "6":
            print(f"Result: {format_number(a)} ** {format_number(b)} = {format_number(exponentiate(a, b))}")
