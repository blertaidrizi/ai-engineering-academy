# Hardcoded PIN
pin_password = "1234"
# Sentinel to check when the user has the provided the correct PIN
is_correct_attempt = False

# Loop that iterates 3 times
for i in range(3):
    # Get the value from the user
    pin_attempt = input("Enter PIN: ").strip()

    # Check if the user provided PIN is the same as the hardcoded one
    if pin_attempt == pin_password:
        is_correct_attempt = True # We switch the sentinel to True in case of correct PIN attempt
        break
    else:
        # We check if we have a positive integer of PIN attempts
        if 2 - i != 0:
            print(f"Try again! {2-i} attempts left!")

if is_correct_attempt:
    print("Welcome back, you are logged in.")
else:
    print("You've entered an incorrect PIN several times. Try again later!")
