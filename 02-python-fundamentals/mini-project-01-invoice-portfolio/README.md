# Invoice Portfolio Processor

## Purpose

This Python program processes invoice records and produces an invoice-level report and a portfolio summary. It validates each invoice, assigns a payment status, calculates outstanding balances and overpayments, and aggregates totals. Eight predefined configurations (T1–T8) demonstrate normal, empty, invalid, and status-priority scenarios.

## Requirements

- Python 3 

## Execution Instructions

1. Save the provided Python code in a file named `invoice_processor.py`.
2. Open a terminal in the directory containing the file.
3. Run:

   ```
    bash
    python invoice_processor.py
   ```

4. Read the output under each `CONFIGURATION T1` through `CONFIGURATION T8` heading. Each configuration is processed separately, with its own counters and totals.

The program prints results for the test datasets. It does not automatically compare the results with expected values or assign PASS/FAIL statuses.

## Business Rules

### Invoice validation

Every invoice must contain these fields:

| Field | Required type | Valid value |
| --- | --- | --- |
| `id` | `str` | Nonempty after removing surrounding whitespace |
| `total` | `int` | Greater than 0 |
| `paid` | `int` | Greater than or equal to 0 |
| `days_overdue` | `int` | Greater than or equal to 0 |

Invalid invoices increase the invalid-record count and are excluded from status counts, monetary totals, overdue IDs, and invoice report lines. The program continues processing subsequent records.

### Payment status priority

The first matching rule determines the status:

1. **OVERPAID:** `paid > total`
2. **PAID:** `paid == total`
3. **OVERDUE:** `paid < total` and `days_overdue > 0`
4. **PARTIALLY_PAID:** `0 < paid < total` and `days_overdue == 0`
5. **UNPAID:** `paid == 0` and `days_overdue == 0`

A fully paid or overpaid invoice retains its payment status even if `days_overdue > 0`. Overdue IDs are recorded only for invoices classified as `OVERDUE`.

### Financial calculations

For each valid invoice:

```
    python
    outstanding = max(total - paid, 0)
    overpayment = max(paid - total, 0)
```

The portfolio summary sums `total`, `paid`, `outstanding`, and `overpayment` across valid invoices only. Each configuration starts with zero totals and empty counts/lists.

## Assumptions

- All monetary amounts are whole numbers in Macedonian denars (MKD); fractional amounts are not supported by the current validation.
- `days_overdue` is supplied as input and is not calculated from invoice dates.
- Each invoice is represented by a dictionary; the input is a list of such dictionaries.
- The five statuses are mutually exclusive, with the priority order defined above.
- An overpayment is tracked separately and does not reduce the outstanding balance of other invoices.
- The program does not check for duplicate invoice IDs or persist results to a database.
- The eight configurations are illustrative test inputs, not automated assertions.

## Sample Output

Example: **Configuration T1**, the baseline six-invoice dataset.

```text
--------------------------------------
CONFIGURATION T1:
--------------------------------------
Invoice ID: INV-101, Computed Status: OVERDUE, Outstanding Amount: 8,000 MKD
Invoice ID: INV-102, Computed Status: PAID, Outstanding Amount: 0 MKD
Invoice ID: INV-103, Computed Status: UNPAID, Outstanding Amount: 9,000 MKD
Invoice ID: INV-104, Computed Status: PARTIALLY_PAID, Outstanding Amount: 10,000 MKD
Invoice ID: INV-105, Computed Status: OVERPAID, Outstanding Amount: 0 MKD
Invoice ID: INV-106, Computed Status: OVERDUE, Outstanding Amount: 10,000 MKD

COMPLETE PORTFOLIO SUMMARY:
Valid/Invalid Records: 6/0
Statuses: PAID 1; UNPAID 1; PARTIALLY_PAID 1; OVERDUE 2; OVERPAID 1
Total invoiced: 61,000 MKD
Total received: 26,000 MKD
Total outstanding: 37,000 MKD
Total overpayment: 2,000 MKD
Overdue IDs: INV-101, INV-106
```
