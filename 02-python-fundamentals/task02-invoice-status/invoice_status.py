# Get the values from the user
invoice_id = input("Enter invoice ID: ").strip()
total_amount = int(input("Total (MKD): "))
amount_paid = int(input("Already paid (MKD): "))
days_overdue = int(input("Days overdue: "))
is_valid = True

# Validate identifier and numeric ranges
if invoice_id == "" or invoice_id == None:
    print("Invalid Invoice ID!")
    is_valid = False

if total_amount<=0:
    print("Invalid Total Amount!")
    is_valid = False

if amount_paid<0:
    print("Invalid Amount Paid!")
    is_valid = False

if days_overdue<0:
    print("Invalid Days Overdue!")
    is_valid = False

# Compute status using ordered if / elif/ else
if is_valid:
    if amount_paid>total_amount:
        status = "OVERPAID"

    if amount_paid==total_amount:
        status = "PAID"

    if amount_paid < total_amount and days_overdue>0:
        status = "OVERDUE"

    if amount_paid>0 and total_amount>amount_paid and days_overdue==0:
        status = "PARTIALLY_PAID"

    if amount_paid==0 and days_overdue==0:
        status = "UNPAID"

    # Compute remaining amount when we have valid inputs
    reamaining = max(total_amount - amount_paid, 0)

    # Print readable output as a summary
    print(f"Invoice: {invoice_id}")
    print(f"Total: {total_amount:,} MKD")
    print(f"Paid: {amount_paid:,} MKD")
    print(f"Days overdue: {days_overdue}")
    print(f"Status: {status}")
    print(f"Remaining: {reamaining:,} MKD")
else:
    print("Status: INVALID")