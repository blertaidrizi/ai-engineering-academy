# List of tasks, where each task is a dictionary with fields title and status
tasks = [
    {"title": "Complete project documentation", "status": "TODO"},
    {"title": "Implement user authentication", "status": "DOING"},
    {"title": "Design database schema", "status": "DONE"},
    {"title": "Write unit tests", "status": "TODO"},
    {"title": "Fix login page bugs", "status": "DOING"},
    {"title": "Set up development environment", "status": "DONE"},
    {"title": "Create REST API endpoints", "status": "TODO"},
    {"title": "Implement search functionality", "status": "DOING"},
    {"title": "Review pull requests", "status": "TODO"},
    {"title": "Deploy application", "status": "DONE"}
]

# Initialize values of count_todo, count_doing and count_done to 0 so that in the loop we accumulate the values
count_todo = 0
count_doing = 0
count_done = 0

# Loop that goes through each task in the tasks list
# We check if status of the task is either TODO, DOING, or DONE. Depending on which case is a match we increment the respective value.
for task in tasks:
    if task["status"]=="TODO":
        count_todo+=1
    elif task["status"]=="DOING":
        count_doing+=1
    else:
        count_done+=1

# Summary
print(f"Number of TODO tasks: {count_todo}")
print(f"Number of DOING tasks: {count_doing}")
print(f"Number of DONE tasks: {count_done}")