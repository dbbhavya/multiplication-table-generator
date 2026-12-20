print("Multiplication Table")
while True:
    try:
        start = int(input("\nEnter a start number: "))
        break
    except ValueError:
        print("Invalid input! Please enter an integer.")
while True:
    try:
        end = int(input("Enter the ending multiplier: "))

        if end >= start:
            break
        else:
            print("Ending number must be greater than or less than starting number")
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


for i in range(start, end + 1):
    print("\nMultiplication table of",i)
    for j in range(1,limit+1):
      print(i, "x", j, "=", j * i)