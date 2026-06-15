print("Hello, World!")

number = input("Enter a number: ")
try:
    number = int(number)
    print(f"You entered the number: {number}")
    if number % 2 == 0:
        print("The number is even.")
    else:
        print("The number is odd.")
except ValueError:
    print("Invalid input. Please enter a valid number.")