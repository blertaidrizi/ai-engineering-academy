# Invoice Status Assistant v0.1

## 1. Overview

Invoice Status Assistant is a simple, rule-based command-line application developed in Python. It allows users to enter invoice information and automatically determines the current payment status of an invoice based on predefined business rules.

The application collects four pieces of information:

1. **Invoice ID** – A unique identifier for the invoice.
2. **Total Amount** – The total amount that needs to be paid, expressed in MKD.
3. **Amount Paid** – The amount that has already been paid, expressed in MKD.
4. **Days Overdue** – The number of days the invoice is overdue.

Based on these inputs, the application validates the provided information, determines the invoice status, calculates the remaining amount, and displays a summary of the invoice.

## 2. Invoice Status Rules

The application supports the following invoice statuses:

| Status | Condition |
|---|---|
| `PAID` | The amount paid is equal to the total invoice amount. |
| `UNPAID` | No payment has been made and the invoice is not overdue. |
| `OVERPAID` | The amount paid exceeds the total invoice amount. |
| `PARTIALLY_PAID` | Some payment has been made, but the invoice is not overdue. |
| `OVERDUE` | The invoice has an outstanding balance and the number of overdue days is greater than zero. |
| `INVALID` | One or more input values do not satisfy the validation rules. |

### Validation Rules

Before calculating the invoice status, the application checks the following conditions:

- The invoice ID must not be empty.
- The total amount must be greater than zero.
- The amount paid must not be negative.
- The number of overdue days must not be negative.

If any of these conditions are violated, the application marks the input as invalid and does not proceed with the invoice status calculation.

### Remaining Amount

For valid inputs, the remaining amount is calculated using:

```python
remaining = max(total_amount - amount_paid, 0)
```

This ensures that the remaining amount cannot be negative, even when an invoice is overpaid.

## 3. How to Run
### Running the Application

Navigate to the project's root directory and execute:

```bash
python 02-python-fundamentals/task02-invoice-status/invoice_status.py
```

Once the application starts, you will be prompted to enter the invoice information:

```text
Enter invoice ID:
Total (MKD):
Already paid (MKD):
Days overdue:
```

Enter the requested values to receive the invoice summary.

## 4. Sample Execution

### Example 1: Partially Paid Invoice

**Input:**

```text
Enter invoice ID: INV-001
Total (MKD): 10000
Already paid (MKD): 4000
Days overdue: 0
```

**Output:**

```text
Invoice: INV-001
Total: 10,000 MKD
Paid: 4,000 MKD
Days overdue: 0
Status: PARTIALLY_PAID
Remaining: 6,000 MKD
```

### Example 2: Overdue Invoice

**Input:**

```text
Enter invoice ID: INV-002
Total (MKD): 15000
Already paid (MKD): 5000
Days overdue: 12
```

**Output:**

```text
Invoice: INV-002
Total: 15,000 MKD
Paid: 5,000 MKD
Days overdue: 12
Status: OVERDUE
Remaining: 10,000 MKD
```

### Example 3: Invalid Invoice

**Input:**

```text
Enter invoice ID:
Total (MKD): 10000
Already paid (MKD): -500
Days overdue: 0
```

**Output:**

```text
Invalid Invoice ID!
Invalid Amount Paid!
Status: INVALID
```

## 5. Assumptions and Limitations

- All monetary values are entered as whole numbers (MKD).
- The application assumes that users provide numeric values when prompted for monetary amounts and overdue days.
- The invoice ID is treated as a text identifier and is not checked against an external database.
- An invoice is considered overdue when it has an outstanding balance and at least one overdue day.
- An invoice with no payment and zero overdue days is considered unpaid.
- An invoice with a payment exceeding its total amount is considered overpaid.
- Input validation currently checks value ranges but does not handle non-numeric input.

