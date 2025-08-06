def get_numbers():
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    return num1, num2

num1, num2 = get_numbers()
print(f"You entered: {num1} and {num2}")
