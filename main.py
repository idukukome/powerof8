def is_power_of_8(num):
    if num <= 0:
        return False

    while num % 8 == 0:
        num = num // 8

    return num == 1

# Example usage
number = int(input("Enter a number: "))
if is_power_of_8(number):
    print(f"{number} is a power of 8.")
else:
    print(f"{number} is NOT a power of 8.")