# Expense list
expenses = [450, 1200, 300, 800, 0]

# Initialize total to 0 so that it accumulates the expenses in the loops
total = 0
# Initialize non_zero_expenses so that it accumulates all the expenses that are non-zero
non_zero_expenses = 0
# Initialize max_expense so that we have a value to compare with 
max_expense = 0

# Loop that goes through each item in the expense list
for expense in expenses:
    total+=expense # Add the expense to the total
    if expense!=0:
        non_zero_expenses+=1 # If expense is non-zero we increment non_zero_expenses by 1
    max_expense = max(max_expense, expense) # We assign the max value between the max_expense and the current expense

# Summary
print(f"Total: {total}")
print(f"Number of Non-zero expenses: {non_zero_expenses}")
print(f"Max expense: {max_expense}")
