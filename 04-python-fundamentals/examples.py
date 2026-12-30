# Example 1
def calculate_balance(total, paid):
    return total-paid

balance_1 = calculate_balance(12000, 3000)
balance_2 = calculate_balance(5000, 5000)
print(balance_1) # 9000
print(balance_2) # 0

# Example 2
def format_invoice(invoice_id, balance, currency = "MKD"):
    return f"{invoice_id}: {balance:,} {currency} outstanding"

print(format_invoice("INV-102", 5000))
print(format_invoice("INV-102", 5000, currency="EUR"))

# Example 3
def bad_total(a, b):
    print(a+b)

def good_total(a, b):
    return a+b

x = bad_total(2, 3)
y = good_total(2, 3)

# Example 4
def classify_invoice(total, paid, days_overdue):
    balance = total - paid
    if balance == 0:
        return "PAID"
    if days_overdue > 0:
        return "OVERDUE"
    if balance!=total:
        return "PARTIALLY_PAID"
    return "UNPAID"

print(classify_invoice(8000, 3000, 12))

# Example 5
def outstanding_amount(total, paid):
    balance = total - paid
    return balance

amount = outstanding_amount(9000, 0)
print(amount)

# Example 6
def is_fully_paid(total: int, paid: int) ->bool:
    """"Return True when the invoice has no remaining balance."""
    return total == paid 

# Example 9
raw_days = input("Days overdue: ")
try:
    days = int(raw_days)
    if days<0:
        raise ValueError("Days overdue must be non-negative")
except ValueError as exc:
    print(f"Invalid input: {exc}")
else:
    print(f"Accepted days: {days}")

# Example 10
def validate_amounts(total, paid):
    if total<0 or paid<0:
        raise ValueError("Amounts must be non-negative")
    if paid>total:
        raise ValueError("Paid amount cannot exceed total")

# Example 11
from pathlib import Path 

path = Path("data")/"notes.txt"
print(path.name)
print(path.suffix)
print(path.parent)

# Example 12
path = Path("notes.txt")
path.write_text("First report\n", encoding="utf-8")
content = path.read_text(encoding="utf-8")
print(content.strip())

# Example 13
with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("Second report\n")

# Example 15
import csv 

with Path("data/invoices.csv").open("r", encoding="utf-8-sig", newline="") as source:
    for row in csv.DictReader(source):
        print(row["invoice_id"], row["total_amount"])

# Example 16
def parse_amount(value, field_name):
    try:
        amount = int(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Invalid {field_name}: {value!r}") from exc
    if amount<0:
        raise ValueError(f"{field_name} cannot be negative")
    return amount

# Example 17
import json

report = {
    "invoice_count": 2,
    "total_amount_mkd":20000, 
    "outstanding_mkd":5000,
    "status_counts":{"PAID":1, "OVERDUE":1, "UNPAID":0} 
}

output = Path("outputs/summary.json")
output.parent.mkdir(parents=True, exist_ok=True)
with output.open("w", encoding="utf-8") as file:
    json.dump(report, file, indent=2, ensure_ascii=False)

# Example 18
with Path("outputs/summary.json").open("r", encoding="utf-8") as file:
    restored = json.load(file)
print(restored["outstanding_mkd"])

# Example 19
def summarize_balances(invoices):
    total_balance = 0
    for invoice in invoices:
        total_balance += invoice["total"] - invoice["paid"]
    return total_balance

records = [{"total":12000, "paid":12000},{"total":8000, "paid":3000}]
print(summarize_balances(records))