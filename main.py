print("Multiplication Table")
while True:
    try:
        number = int(input("\nEnter a number: "))
        break
    except ValueError:
        print("Invalid input! Please enter an integer.")
while True:
    try:
        limit = int(input("Enter the ending multiplier: "))

        if limit > 0:
            break
        else:
            print("Ending multiplier must be greater than 0.")
    except ValueError:
        print("Invalid input! Please enter an integer.")
print("\nMultiplication Table of", number)

for i in range(1, limit + 1):
    print(number, "x", i, "=", number * i)