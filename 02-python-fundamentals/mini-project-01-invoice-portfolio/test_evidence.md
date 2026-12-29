# Acceptance Tests
## Test T1
Scenario: The baseline six-invoice dataset 
Expected Behavior: Match every total in section 11.6 
Pass/Fail Status: PASS

### Input
```
    python 
    invoices = [
        {"id": "INV-101", "total": 12000, "paid": 4000, "days_overdue": 8},
        {"id": "INV-102", "total": 8000, "paid": 8000, "days_overdue": 0},
        {"id": "INV-103", "total": 9000, "paid": 0, "days_overdue": 0},
        {"id": "INV-104", "total": 15000, "paid": 5000, "days_overdue": 0},
        {"id": "INV-105", "total": 7000, "paid": 9000, "days_overdue": 0},
        {"id": "INV-106", "total": 10000, "paid": 0, "days_overdue": 15},
    ]
```

### Output
```
    bash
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

## Test T2
Scenario: Empty invoice list 
Expected: Behavior: Zero totals; no crash
Pass/Fail Status: PASS

### Input
```
    python 
    invoices = []
```

### Output
```
    bash 
    
    COMPLETE PORTFOLIO SUMMARY:
    Valid/Invalid Records: 0/0
    Statuses: PAID 0; UNPAID 0; PARTIALLY_PAID 0; OVERDUE 0; OVERPAID 0
    Total invoiced: 0 MKD
    Total received: 0 MKD
    Total outstanding: 0 MKD
    Total overpayment: 0 MKD
    Overdue IDs: 
```

## Test T3
Scenario: Add invoice with total = 0.
Expected Behavior: INVALID; exclude from totals
Pass/Fail Status: PASS

### Input
```
    python 
    invoices = [
        {"id": "INV-101", "total": 12000, "paid": 4000, "days_overdue": 8},
        {"id": "INV-102", "total": 8000, "paid": 8000, "days_overdue": 0},
        {"id": "INV-103", "total": 9000, "paid": 0, "days_overdue": 0},
        {"id": "INV-104", "total": 15000, "paid": 5000, "days_overdue": 0},
        {"id": "INV-105", "total": 7000, "paid": 9000, "days_overdue": 0},
        {"id": "INV-106", "total": 10000, "paid": 0, "days_overdue": 15},
        {"id": "INV-107", "total": 0, "paid": 0, "days_overdue": 15},
    ]
```

### Output
```
    bash
    Invoice ID: INV-101, Computed Status: OVERDUE, Outstanding Amount: 8,000 MKD
    Invoice ID: INV-102, Computed Status: PAID, Outstanding Amount: 0 MKD
    Invoice ID: INV-103, Computed Status: UNPAID, Outstanding Amount: 9,000 MKD
    Invoice ID: INV-104, Computed Status: PARTIALLY_PAID, Outstanding Amount: 10,000 MKD
    Invoice ID: INV-105, Computed Status: OVERPAID, Outstanding Amount: 0 MKD
    Invoice ID: INV-106, Computed Status: OVERDUE, Outstanding Amount: 10,000 MKD

    COMPLETE PORTFOLIO SUMMARY:
    Valid/Invalid Records: 6/1
    Statuses: PAID 1; UNPAID 1; PARTIALLY_PAID 1; OVERDUE 2; OVERPAID 1
    Total invoiced: 61,000 MKD
    Total received: 26,000 MKD
    Total outstanding: 37,000 MKD
    Total overpayment: 2,000 MKD
    Overdue IDs: INV-101, INV-106
```

## Test T4
Scenario: Add invoice with paid = -50
Expected Behavior: INVALID; exclude from totals
Pass/Fail Status: PASS

### Input
```
    python 
    invoices = [
        {"id": "INV-101", "total": 12000, "paid": 4000, "days_overdue": 8},
        {"id": "INV-102", "total": 8000, "paid": 8000, "days_overdue": 0},
        {"id": "INV-103", "total": 9000, "paid": 0, "days_overdue": 0},
        {"id": "INV-104", "total": 15000, "paid": 5000, "days_overdue": 0},
        {"id": "INV-105", "total": 7000, "paid": 9000, "days_overdue": 0},
        {"id": "INV-106", "total": 10000, "paid": 0, "days_overdue": 15},
        {"id": "INV-107", "total": 10000, "paid": -50, "days_overdue": 15},
    ]
```

### Output
```
    bash
    Invoice ID: INV-101, Computed Status: OVERDUE, Outstanding Amount: 8,000 MKD
    Invoice ID: INV-102, Computed Status: PAID, Outstanding Amount: 0 MKD
    Invoice ID: INV-103, Computed Status: UNPAID, Outstanding Amount: 9,000 MKD
    Invoice ID: INV-104, Computed Status: PARTIALLY_PAID, Outstanding Amount: 10,000 MKD
    Invoice ID: INV-105, Computed Status: OVERPAID, Outstanding Amount: 0 MKD
    Invoice ID: INV-106, Computed Status: OVERDUE, Outstanding Amount: 10,000 MKD

    COMPLETE PORTFOLIO SUMMARY:
    Valid/Invalid Records: 6/1
    Statuses: PAID 1; UNPAID 1; PARTIALLY_PAID 1; OVERDUE 2; OVERPAID 1
    Total invoiced: 61,000 MKD
    Total received: 26,000 MKD
    Total outstanding: 37,000 MKD
    Total overpayment: 2,000 MKD
    Overdue IDs: INV-101, INV-106
```

## Test T5
Scenario: Add fully paid invoice with days_overdue > 0
Expected Behavior: PAID win by priority
Pass/Fail Status: PASS

### Input 
```
    python 
    invoices = [
        {"id": "INV-101", "total": 12000, "paid": 4000, "days_overdue": 8},
        {"id": "INV-102", "total": 8000, "paid": 8000, "days_overdue": 0},
        {"id": "INV-103", "total": 9000, "paid": 0, "days_overdue": 0},
        {"id": "INV-104", "total": 15000, "paid": 5000, "days_overdue": 0},
        {"id": "INV-105", "total": 7000, "paid": 9000, "days_overdue": 0},
        {"id": "INV-106", "total": 10000, "paid": 0, "days_overdue": 15},
        {"id": "INV-107", "total": 10000, "paid": 10000, "days_overdue": 15},
    ]
```

### Output
```
    bash
    Invoice ID: INV-101, Computed Status: OVERDUE, Outstanding Amount: 8,000 MKD
    Invoice ID: INV-102, Computed Status: PAID, Outstanding Amount: 0 MKD
    Invoice ID: INV-103, Computed Status: UNPAID, Outstanding Amount: 9,000 MKD
    Invoice ID: INV-104, Computed Status: PARTIALLY_PAID, Outstanding Amount: 10,000 MKD
    Invoice ID: INV-105, Computed Status: OVERPAID, Outstanding Amount: 0 MKD
    Invoice ID: INV-106, Computed Status: OVERDUE, Outstanding Amount: 10,000 MKD
    Invoice ID: INV-107, Computed Status: PAID, Outstanding Amount: 0 MKD

    COMPLETE PORTFOLIO SUMMARY:
    Valid/Invalid Records: 7/0
    Statuses: PAID 2; UNPAID 1; PARTIALLY_PAID 1; OVERDUE 2; OVERPAID 1
    Total invoiced: 71,000 MKD
    Total received: 36,000 MKD
    Total outstanding: 37,000 MKD
    Total overpayment: 2,000 MKD
    Overdue IDs: INV-101, INV-106
```

## Test T6
Scenario: Add partly paid overdue invoice
Expected Behavior: OVERDUE; outstanding>0
Pass/Fail Status: PASS

### Input
```
    python
    invoices = [
        {"id": "INV-101", "total": 12000, "paid": 4000, "days_overdue": 8},
        {"id": "INV-102", "total": 8000, "paid": 8000, "days_overdue": 0},
        {"id": "INV-103", "total": 9000, "paid": 0, "days_overdue": 0},
        {"id": "INV-104", "total": 15000, "paid": 5000, "days_overdue": 0},
        {"id": "INV-105", "total": 7000, "paid": 9000, "days_overdue": 0},
        {"id": "INV-106", "total": 10000, "paid": 0, "days_overdue": 15},
        {"id": "INV-107", "total": 10000, "paid": 5000, "days_overdue": 15},
    ]
```

### Output
```
    bash
    Invoice ID: INV-101, Computed Status: OVERDUE, Outstanding Amount: 8,000 MKD
    Invoice ID: INV-102, Computed Status: PAID, Outstanding Amount: 0 MKD
    Invoice ID: INV-103, Computed Status: UNPAID, Outstanding Amount: 9,000 MKD
    Invoice ID: INV-104, Computed Status: PARTIALLY_PAID, Outstanding Amount: 10,000 MKD
    Invoice ID: INV-105, Computed Status: OVERPAID, Outstanding Amount: 0 MKD
    Invoice ID: INV-106, Computed Status: OVERDUE, Outstanding Amount: 10,000 MKD
    Invoice ID: INV-107, Computed Status: OVERDUE, Outstanding Amount: 5,000 MKD

    COMPLETE PORTFOLIO SUMMARY:
    Valid/Invalid Records: 7/0
    Statuses: PAID 1; UNPAID 1; PARTIALLY_PAID 1; OVERDUE 3; OVERPAID 1
    Total invoiced: 71,000 MKD
    Total received: 31,000 MKD
    Total outstanding: 42,000 MKD
    Total overpayment: 2,000 MKD
    Overdue IDs: INV-101, INV-106, INV-107
```

## Test T7
Scenario: Add overpaid invoice with days_overdue > 0
Expected Behavior: OVERPAID wins by priority
Pass/Fail Status: PASS

### Input
```
    python 
    invoices = [
        {"id": "INV-101", "total": 12000, "paid": 4000, "days_overdue": 8},
        {"id": "INV-102", "total": 8000, "paid": 8000, "days_overdue": 0},
        {"id": "INV-103", "total": 9000, "paid": 0, "days_overdue": 0},
        {"id": "INV-104", "total": 15000, "paid": 5000, "days_overdue": 0},
        {"id": "INV-105", "total": 7000, "paid": 9000, "days_overdue": 0},
        {"id": "INV-106", "total": 10000, "paid": 0, "days_overdue": 15},
        {"id": "INV-107", "total": 10000, "paid": 50000, "days_overdue": 15},
    ]
```

### Output
```
    bash
    Invoice ID: INV-101, Computed Status: OVERDUE, Outstanding Amount: 8,000 MKD
    Invoice ID: INV-102, Computed Status: PAID, Outstanding Amount: 0 MKD
    Invoice ID: INV-103, Computed Status: UNPAID, Outstanding Amount: 9,000 MKD
    Invoice ID: INV-104, Computed Status: PARTIALLY_PAID, Outstanding Amount: 10,000 MKD
    Invoice ID: INV-105, Computed Status: OVERPAID, Outstanding Amount: 0 MKD
    Invoice ID: INV-106, Computed Status: OVERDUE, Outstanding Amount: 10,000 MKD
    Invoice ID: INV-107, Computed Status: OVERPAID, Outstanding Amount: 0 MKD

    COMPLETE PORTFOLIO SUMMARY:
    Valid/Invalid Records: 7/0
    Statuses: PAID 1; UNPAID 1; PARTIALLY_PAID 1; OVERDUE 2; OVERPAID 2
    Total invoiced: 71,000 MKD
    Total received: 76,000 MKD
    Total outstanding: 37,000 MKD
    Total overpayment: 42,000 MKD
    Overdue IDs: INV-101, INV-106
```

## Test T8
Scenario: Add invoice with blank ID or missing required key
Expected Behavior: INVALID; process remaining records
Pass/Fail Status: PASS

### Input
```
    python 
    invoices = [
        {"id": "INV-101", "total": 12000, "paid": 4000, "days_overdue": 8},
        {"id": "INV-102", "total": 8000, "paid": 8000, "days_overdue": 0},
        {"id": "INV-103", "total": 9000, "paid": 0, "days_overdue": 0},
        {"id": "INV-104", "total": 15000, "paid": 5000, "days_overdue": 0},
        {"id": "INV-105", "total": 7000, "paid": 9000, "days_overdue": 0},
        {"id": "INV-106", "total": 10000, "paid": 0, "days_overdue": 15},
        {"total": 10000, "paid": 50000, "days_overdue": 15},
    ]
```

### Output
```
    bash
    Invoice ID: INV-101, Computed Status: OVERDUE, Outstanding Amount: 8,000 MKD
    Invoice ID: INV-102, Computed Status: PAID, Outstanding Amount: 0 MKD
    Invoice ID: INV-103, Computed Status: UNPAID, Outstanding Amount: 9,000 MKD
    Invoice ID: INV-104, Computed Status: PARTIALLY_PAID, Outstanding Amount: 10,000 MKD
    Invoice ID: INV-105, Computed Status: OVERPAID, Outstanding Amount: 0 MKD
    Invoice ID: INV-106, Computed Status: OVERDUE, Outstanding Amount: 10,000 MKD

    COMPLETE PORTFOLIO SUMMARY:
    Valid/Invalid Records: 6/1
    Statuses: PAID 1; UNPAID 1; PARTIALLY_PAID 1; OVERDUE 2; OVERPAID 1
    Total invoiced: 61,000 MKD
    Total received: 26,000 MKD
    Total outstanding: 37,000 MKD
    Total overpayment: 2,000 MKD
    Overdue IDs: INV-101, INV-106
```