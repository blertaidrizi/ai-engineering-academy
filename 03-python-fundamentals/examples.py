# Example 1
for day in ["Monday", "Tuesday", "Wednesday"]:
    print(f"Coding on {day}")

# Example 2
for number in range(5):
    print(number)

for number in range(2, 11, 2):
    print(number)

# Example 3
total_hours = 0
for hours in [2, 3, 1, 4]:
    total_hours+=hours
print(f"Total study time: {total_hours}")

# Example 4
topics = ["Python", "Pandas", "ML"]
for position, topic in enumerate(topics, start=1):
    print(f"{position} {topic}")

# Example 5
attempt = 1
while attempt<=3:
    print(f"Attempt {attempt}")
    attempt+=1

# Example 6
while True:
    answer = input("Type yes to continue, no to stop: ").lower()
    if answer=="no":
        print("Session finished")
        break;
    if answer !="yes":
        print("Please type yes or no")
        continue
    print("Starting another exercise")

# Example 7
invoice_amounts = [12000, 8000, 9000, 15000]
print(invoice_amounts[0]) # 12000
print(invoice_amounts[-1]) # 15000
print(len(invoice_amounts)) # 4

# Example 8
amounts = [100, 200, 300]
amounts.append(400)
amounts[1] = 250
removed = amounts.pop()
print(amounts)
print(removed)

# Example 9
scores = [65, 70, 80, 90, 100]
print(scores[1:4]) # 70, 80, 90
print(scores[:2]) # 65, 70
print(scores[-2:]) # 90, 100

# Example 10
payments = [8000, 0, 1500, 0, 3200]
nonzero_payments = []
for payment in payments:
    if payment > 0:
        nonzero_payments.append(payment)
print(nonzero_payments) # 8000, 1500, 3200

# Example 11
scores = [92, 41, 72, 50, 37]
passed = 0
for score in scores:
    if score>=50:
        passed+=1
print(f"Passed: {passed}/{len(scores)}")

# Example 12
values = [0, 1, 0, 2, 3]
cleaned = []
for value in values:
    if value!=0:
        cleaned.append(value)
print(cleaned) # [1, 2, 3]

# Example 13
invoice = {
    "id": "INV-101",
    "total":12000,
    "paid":4000,
    "days_overdue": 8
}

print(invoice["id"])
print(invoice["total"]-invoice["paid"])

# Example 14
invoice["customer"] = "Demo Customer"
invoice["paid"] = 5000
print(invoice.get("currency", "MKD"))
print("status" in invoice)

# Example 15
record = {
    "course": "AI Engineering",
    "month": 1
}

for key, value in record.items():
    print(f"{key}: {value}")

# Example 16
invoices = [
    {"id": "INV-101", "total":12000, "paid":4000},
    {"id": "INV-102", "total": 8000, "paid": 8000},
    {"id": "INV-103", "total": 9000, "paid": 0}
]

for invoice in invoices:
    remaining = invoice["total"]-invoice["paid"]
    print(remaining)

# Example 17
target_id = "INV-102"
found = None
for invoice in invoices:
    if invoice["id"]==target_id:
        found = invoice
        break

if found is None:
    print("Invoice is not found")
else:
    print(f"Found: {found["id"]}")

# Example 18
invoices = [
    {"id": "A", "total": 5000, "paid": 2000},
    {"id": "B", "total": 2000, "paid": 2000},
    {"id": "C", "total": 3000, "paid": 0},
]

open_count = 0
outstanding = 0

for record in invoices:
    remaining = record["total"]-record["paid"]
    if remaining>0:
        open_count+=1
        outstanding+=remaining
print(open_count, outstanding)

# Example 19
invoices = []
count = len(invoices)
if count==0:
    print("No invoices available")