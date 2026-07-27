def print_table(number):
    print(f"Multiplication Table for {number}:")
    for i in range(1, 13):
        print(f"{number} x {i} = {number * i}")

def print_all_tables(n):
    if n <= 0:
        print("Error: Please enter a positive integer greater than 0.")
        return
    for num in range(1, n + 1):
        print_table(num)
        if num < n:
            print("---------------------------")

number = int(input("Enter a number for its multiplication table: "))
if number <= 0:
    print("Error: Please enter a positive integer greater than 0.")
else:
    print()
    print_table(number)

print()
print("==============================")
print()

n = int(input("Enter N to print all tables from 1 to N: "))
print()
print_all_tables(n)
