def calculate_sum(arr):
    total = 0
    for num in arr:
        total += num
    return total

def calculate_average(arr):
    if len(arr) == 0:
        return 0
    return calculate_sum(arr) / len(arr)

def find_maximum(arr):
    if len(arr) == 0:
        return None
    max_val = arr[0]
    for num in arr:
        if num > max_val:
            max_val = num
    return max_val

def find_minimum(arr):
    if len(arr) == 0:
        return None
    min_val = arr[0]
    for num in arr:
        if num < min_val:
            min_val = num
    return min_val

n = int(input("How many numbers? "))

if n <= 0:
    print("Error: Please enter a positive integer greater than 0.")
else:
    numbers = []
    for i in range(1, n + 1):
        num = float(input(f"Enter number {i}: "))
        numbers.append(num)

    total = calculate_sum(numbers)
    average = calculate_average(numbers)
    maximum = find_maximum(numbers)
    minimum = find_minimum(numbers)

    print("\nResults:")
    print(f"Sum:     {total}")
    print(f"Average: {average}")
    print(f"Maximum: {maximum}")
    print(f"Minimum: {minimum}")
