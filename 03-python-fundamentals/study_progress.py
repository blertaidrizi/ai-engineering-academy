# List of students with keys: name, hours, and tasks
students = [
    {"name": "Lira", "hours": 8, "tasks": 3},
    {"name": "Arben", "hours": 4, "tasks": 1},
    {"name": "Sara", "hours": 11, "tasks": 4},
    {"name": "Blerta", "hours": 8, "tasks": 4} # this student is eligible, so ready students will be increased by 1, and total_hours will be 31
]

# Initialize the variables before the loop.
# ready_students starts as an empty list because we will
# add the names of students who meet the eligibility criteria.
ready_students = []
# total_hours starts at 0 because we will accumulate
# the study hours of all students.
total_hours = 0

for student in students:
    total_hours+=student["hours"] # First iteration: 8, Second iteration: 8 + 4 = 12, Third iteration: 8 + 4 + 11 = 23
    if student["hours"]>=6 and student["tasks"]>=2:
        ready_students.append(student["name"])

print(f"Study hours: {total_hours}")
print(f"Project-ready: {len(ready_students)}") # Lira and Sara. Arben is not eligible because 4 hours is less than 6 and q is less than 2, which are the conditions in line 15 for eligibility
for name in ready_students:
    print(f"- {name}")