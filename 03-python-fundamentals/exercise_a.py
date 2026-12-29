# We use a while loop to prompt the user until he provides a valid number
while True:

    # Get the value from the user
    number = int(input("Enter a positive integer: ").strip())

    # Validate if the number provided is a positive integer
    if number>0:
        # Loop that goes through 1 to 11, excluding 11
        for i in range(1, 11):
            print(f"{i} * {number} = {i*number}")
        break
    else:
        print("Invalid number! Try Again!") # When the number is invalid, the error message is printed