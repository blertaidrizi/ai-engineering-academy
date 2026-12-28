#==========================================
# Exercise A - Personal Learning Report
#==========================================

# Get the input from the user
name = input("Enter your name: ").strip()
academy = input("Enter academy: ").strip()
sprint = int(input("Enter sprint: ").strip())
weekly_hours = float(input("Enter weekly hours: ").strip())

# Summary print
print(f"Name: {name}")
print(f"Academy: {academy}")

# Check if sprint is a negative value
if sprint < 0:
    print("Sprint: 0") # if sprint is negative, then we print 0
else:
    print(f"Sprint: {sprint}")

# Check if weekly_hours is a negative value
if weekly_hours<0:
    print("Weekly hours: 0.0 h/week") # if weekly_hours is negative, then we print 0
else:
    print(f"Weekly hours: {weekly_hours:.1f} h/week") # format the weekly_hours so that it only displays one decimal point

# Increment the sprint
sprint += 1

# Check if sprint is a negative value
if sprint < 0:
    print("New Sprint: 0") # if sprint is negative, then we print 0
else:
    print(f"New Sprint: {sprint}")

#==========================================
# Exercise B - Duration Converter
#==========================================

duration = 185

hours = duration//60 # we take the floor division of duration and assign it to hours
minutes = duration%60 # we take the remainder of duration after division with 60 and assign it to minutes

# Display the hours and minutes
print(f"{hours} hours and {minutes} minutes")

#==========================================
# Exercise C - Price Discount
#==========================================

# Get the values from the user
price = int(input("Enter a price: ").strip())
discount = int(input("Enter a discount: ").strip())

# Calculate the discounted price by subtracting price * discount% from the price
discounted_price = price - price*discount/100

# Display the discounted_price in the format of 2 decimal points
print(f"Reduced price: {discounted_price:.2f}")

#==========================================
# Exercise D - Score Classification
#==========================================

# Get the value for score from the user
score = int(input("Enter a score: ").strip())

# Check if score is outside [0, 100]
if score>100 or score<0:
    print("Invalid") # if the score is outside [0, 100], then print Invalid
else:
    if score >= 90:
        print("Excellent")
    elif score>=50:
        print("Passed")
    else:
        print("Needs improvement")

#==========================================
# Exercise E - Trace the Boolean Values
#==========================================

a = 6
b = 3

print(a>5 and b<2) # False. Because a is larger than 5 it will be true, but b is not smaller than 2 which returns false. False and True returns False.
print(a==6 or b==0) # True. Here we need only one statement to be true, that statement is a == 6
print(not(a<b)) # True. a is larger than b, so it returns False, but because of not operator, it switches False to True

#==========================================
# Exercise F - Find the Two Errors
#==========================================

user_age = int(input("Age: ")) # we need to convert the str value to int with the int method
if user_age>=18:
    print("Adult") # we need to indent the line
else:
    print("Minor")