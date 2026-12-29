invoices_1= [
        {"id": "INV-101", "total": 12000, "paid": 4000, "days_overdue": 8},
        {"id": "INV-102", "total": 8000, "paid": 8000, "days_overdue": 0},
        {"id": "INV-103", "total": 9000, "paid": 0, "days_overdue": 0},
        {"id": "INV-104", "total": 15000, "paid": 5000, "days_overdue": 0},
        {"id": "INV-105", "total": 7000, "paid": 9000, "days_overdue": 0},
        {"id": "INV-106", "total": 10000, "paid": 0, "days_overdue": 15},
    ]

invoices_2 = []

invoices_3 = [
        {"id": "INV-101", "total": 12000, "paid": 4000, "days_overdue": 8},
        {"id": "INV-102", "total": 8000, "paid": 8000, "days_overdue": 0},
        {"id": "INV-103", "total": 9000, "paid": 0, "days_overdue": 0},
        {"id": "INV-104", "total": 15000, "paid": 5000, "days_overdue": 0},
        {"id": "INV-105", "total": 7000, "paid": 9000, "days_overdue": 0},
        {"id": "INV-106", "total": 10000, "paid": 0, "days_overdue": 15},
        {"id": "INV-107", "total": 0, "paid": 0, "days_overdue": 15},
    ]

invoices_4 = [
        {"id": "INV-101", "total": 12000, "paid": 4000, "days_overdue": 8},
        {"id": "INV-102", "total": 8000, "paid": 8000, "days_overdue": 0},
        {"id": "INV-103", "total": 9000, "paid": 0, "days_overdue": 0},
        {"id": "INV-104", "total": 15000, "paid": 5000, "days_overdue": 0},
        {"id": "INV-105", "total": 7000, "paid": 9000, "days_overdue": 0},
        {"id": "INV-106", "total": 10000, "paid": 0, "days_overdue": 15},
        {"id": "INV-107", "total": 10000, "paid": -50, "days_overdue": 15},
    ]

invoices_5 = [
    {"id": "INV-101", "total": 12000, "paid": 4000, "days_overdue": 8},
        {"id": "INV-102", "total": 8000, "paid": 8000, "days_overdue": 0},
        {"id": "INV-103", "total": 9000, "paid": 0, "days_overdue": 0},
        {"id": "INV-104", "total": 15000, "paid": 5000, "days_overdue": 0},
        {"id": "INV-105", "total": 7000, "paid": 9000, "days_overdue": 0},
        {"id": "INV-106", "total": 10000, "paid": 0, "days_overdue": 15},
        {"id": "INV-107", "total": 10000, "paid": 10000, "days_overdue": 15},
]

invoices_6 = [
        {"id": "INV-101", "total": 12000, "paid": 4000, "days_overdue": 8},
        {"id": "INV-102", "total": 8000, "paid": 8000, "days_overdue": 0},
        {"id": "INV-103", "total": 9000, "paid": 0, "days_overdue": 0},
        {"id": "INV-104", "total": 15000, "paid": 5000, "days_overdue": 0},
        {"id": "INV-105", "total": 7000, "paid": 9000, "days_overdue": 0},
        {"id": "INV-106", "total": 10000, "paid": 0, "days_overdue": 15},
        {"id": "INV-107", "total": 10000, "paid": 5000, "days_overdue": 15},
]

invoices_7 = [
    {"id": "INV-101", "total": 12000, "paid": 4000, "days_overdue": 8},
        {"id": "INV-102", "total": 8000, "paid": 8000, "days_overdue": 0},
        {"id": "INV-103", "total": 9000, "paid": 0, "days_overdue": 0},
        {"id": "INV-104", "total": 15000, "paid": 5000, "days_overdue": 0},
        {"id": "INV-105", "total": 7000, "paid": 9000, "days_overdue": 0},
        {"id": "INV-106", "total": 10000, "paid": 0, "days_overdue": 15},
        {"id": "INV-107", "total": 10000, "paid": 50000, "days_overdue": 15},
]

invoices_8 = [
        {"id": "INV-101", "total": 12000, "paid": 4000, "days_overdue": 8},
        {"id": "INV-102", "total": 8000, "paid": 8000, "days_overdue": 0},
        {"id": "INV-103", "total": 9000, "paid": 0, "days_overdue": 0},
        {"id": "INV-104", "total": 15000, "paid": 5000, "days_overdue": 0},
        {"id": "INV-105", "total": 7000, "paid": 9000, "days_overdue": 0},
        {"id": "INV-106", "total": 10000, "paid": 0, "days_overdue": 15},
        {"total": 10000, "paid": 50000, "days_overdue": 15},
]

configurations = {
    "T1": invoices_1,
    "T2": invoices_2,
    "T3": invoices_3,
    "T4": invoices_4, 
    "T5": invoices_5, 
    "T6": invoices_6, 
    "T7": invoices_7,
    "T8": invoices_8
}

for test_id, invoices in configurations.items():

    status_counts = {
        "PAID": 0, 
        "UNPAID": 0, 
        "PARTIALLY_PAID": 0, 
        "OVERDUE": 0, 
        "OVERPAID": 0,
    }

    invalid_count = 0
    total_invoiced = 0
    total_received = 0
    total_outstanding = 0
    total_overpayment = 0
    overdue_ids = []

    print("--------------------------------------")
    print(f"CONFIGURATION {test_id}:")
    print("--------------------------------------")
    for invoice in invoices:
        # TODO: validate required fields and values

        required_fields = ["id", "total", "paid", "days_overdue"]
        is_valid = all(field in invoice for field in required_fields)

        if is_valid:
            is_valid = (
                isinstance(invoice["id"], str) and
                invoice["id"].strip()!="" and
                type(invoice["total"]) == int and
                type(invoice["paid"]) == int and
                type(invoice["days_overdue"]) == int and
                invoice["total"]>0 and
                invoice["paid"]>=0 and
                invoice["days_overdue"]>=0
            )

        if not is_valid:
            invalid_count+=1
            continue

        # TODO: classify the invoice using the ordered rules
        status = ""
        if invoice["paid"]>invoice["total"]:
            status = "OVERPAID"
        elif invoice["paid"]==invoice["total"]:
            status = "PAID"
        elif invoice["paid"]<invoice["total"] and invoice["days_overdue"]>0:
            status = "OVERDUE"
            overdue_ids.append(invoice["id"])
        elif invoice["paid"]>0 and invoice["total"]>invoice["paid"] and invoice["days_overdue"]==0:
            status = "PARTIALLY_PAID"
        else:
            status = "UNPAID"
        status_counts[status]+=1

        # TODO: Compute outstanding and overpayment
        outstanding = max(invoice["total"] - invoice["paid"], 0)
        overpayment = max(invoice["paid"] - invoice["total"], 0)
            
        # TODO: Update totals, counts, and overdue_ids 
        total_invoiced+=invoice["total"]
        total_received+=invoice["paid"]
        total_outstanding+=outstanding
        total_overpayment+=overpayment

        # TODO: Print the invoice report line
        print(
            f"Invoice ID: {invoice['id']}, "
            f"Computed Status: {status}, "
            f"Outstanding Amount: {outstanding:,} MKD"
        )

    # TODO: Print the complete portfolio summary
    print()
    print("COMPLETE PORTFOLIO SUMMARY:")
    print(f"Valid/Invalid Records: {len(invoices)-invalid_count}/{invalid_count}") 

    statuses = ""

    for key, value in status_counts.items():
        statuses += key + ' ' + str(value) + '; '

    print(f"Statuses: {statuses.strip()[:len(statuses)-2]}") 
    print(f"Total invoiced: {total_invoiced:,} MKD")
    print(f"Total received: {total_received:,} MKD")
    print(f"Total outstanding: {total_outstanding:,} MKD")
    print(f"Total overpayment: {total_overpayment:,} MKD")

    overdue_ids_str = ""

    for i in overdue_ids:
        overdue_ids_str+=i + ", "

    print(f"Overdue IDs: {overdue_ids_str[:len(overdue_ids_str)-2]}")
    print()