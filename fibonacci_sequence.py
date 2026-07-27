def print_fibonacci(n):
    if n <= 0:
        print("Error: Please enter a positive integer greater than 0.")
        return
    a, b = 0, 1
    sequence = []
    for i in range(n):
        sequence.append(a)
        a, b = b, a + b
    print("Fibonacci sequence:", end=" ")
    for num in sequence:
        print(num, end=" ")
    print()

def is_fibonacci(number):
    if number < 0:
        return False
    a, b = 0, 1
    while a < number:
        a, b = b, a + b
    return a == number

n = int(input("How many terms? "))
print_fibonacci(n)
print()
number = int(input("Enter a number to check: "))
if is_fibonacci(number):
    print(f"{number} is a Fibonacci number.")
else:
    print(f"{number} is NOT a Fibonacci number.")
