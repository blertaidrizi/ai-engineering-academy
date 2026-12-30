# It loops until the user provides a valid value for the number variable
while True:
    # Assigns a value to number. If the value is not valid, it displays an error message and then prompts 
    # the user for another number. If the value is valid, it breaks from the loop
    try: 
        number = int(input("Enter a number: "))
        break
    except ValueError as exc:
        print(f"Invalid number: {exc}")
        print("Try Again!") 

# Prints the number
print(f"Your number is {number}")