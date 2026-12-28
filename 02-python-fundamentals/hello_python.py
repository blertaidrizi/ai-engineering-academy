# Example 1
print("Welcome to Eduperia AI Engineering Academy!")
print((2+3)*4) # will be 20

# Example 2
student_name = "Lira"
completed_tasks = 2
weekly_hours = 7.5
is_active = True

completed_tasks = completed_tasks + 1
print(student_name, completed_tasks) # Lira 3 (because we incremented completed_tasks by 1)
print(type(weekly_hours)) # will be <class 'float'>

# Example 3
invoice_id = "INV-101"
remaining_amount = 8000
remaining_amount += 500 # same as remaining_amount = remaining_amount + 500, it increments the remaining_amount by 500

# Example 4
total_minutes = 185
hours = total_minutes // 60 
minutes = total_minutes % 60
print(f"{hours} hours and {minutes} minutes")

average = (20+30+40)/3
print(average) # will be 30

# Example 5
product = "Accountomation"
version = "0.1"
print(product + " v" + version) # will be Accountomation v0.1
print(f"Developing {product} v{version}") # will be Developing Accountomation v0.1

invoice_total = 12000
print(f"Total: {invoice_total:,} MKD")
print(" Invoice Status ".strip().lower())

# Example 6
#name = input("Enter your name: ").strip()
#hours_text = input("Enter Weekly Study Hours: ").strip()
name = "Blerta"
hours_text = "8"
hours = float(hours_text)
print(f"{name} plans to study {hours:.1f} h/week")

# Example 7
# value = input("Enter an integer: ")
value = 5
print(value+value) # typing 5 will return 55 because at this point value is of type str
number = int(value)
print(number+number) # typing 5 will return 10 because we converted value to type int

# Example 8
hours = 8.375
print(f"Weekly hours: {hours:.2f}") # Weekly hours: 8.38, it also rounds
print("AI", "Engineering", sep=" | ") # AI | Engineering

# Example 9
completed_tasks = 4
attendance = 85
eligible = completed_tasks>=3 and attendance>=70
needs_support = completed_tasks<3 or attendance<70
print(eligible) # True
print (not needs_support) # True

# Example 10
study_hours = 6
if study_hours >=10:
    print("Advanced practical work")
elif study_hours>=5:
    print("Regular labs and assignments") # this will be printed
else:
    print("Short daily sessions")

# Example 11
score = 92
if score >= 90:
    grade = "A" 
elif score>=80:
    grade = "B"
else:
    grade = "Below B"
print(grade) # A