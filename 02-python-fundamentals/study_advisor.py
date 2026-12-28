# Get the values from the user
name = input("Your name: ").strip()
weekly_hours = float(input("Hours per week:"))

# Check first if weekly_hours is negative
if weekly_hours<0:
    print("Error: hours cannot be negative")
else:
    daily_average = weekly_hours/7
    if weekly_hours>=10:
        suggestion = "Project-focused practice"
    elif weekly_hours>=5:
        suggestion = "Regular labs and assignments"
    else:
        suggestion = "Short daily practice"

# Summary
print(f"Student: {name}") # Blerta
print(f"Daily Average: {daily_average:.2f} h") # 5 if weekly hours is 35
print(f"Plan: {suggestion}") # Project-focused practice