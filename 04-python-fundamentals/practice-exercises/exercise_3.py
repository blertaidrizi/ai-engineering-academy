# Defined a function that takes total amount, paid amount and days overdue and checks if the values are valid. 
# If they are valid it implicitly returns None, otherwise it raises a ValueError
def validate_invoice(total, paid, days_overdue):
    """Validate invoice values and raise ValueError for invalid inputs."""
    if total<0:
        raise ValueError("Total cannot be negative")
    if paid<0:
        raise ValueError("Paid amount cannot be negative")
    if days_overdue<0:
        raise ValueError("Overdue days cannot be negative")
    if paid>total:
        raise ValueError("Paid amount cannot be greater than the total amount")

def main():
    # Testing set for each edge case
    testing_set = [
        {
            "test_id": 1,
            "total": 100,
            "paid": 20, 
            "days_overdue": 3,
        },
        {
            "test_id": 2,
            "total": -100,
            "paid": 20, 
            "days_overdue": 3,
        },
        {
            "test_id": 3,
            "total": 100,
            "paid": -20, 
            "days_overdue": 3,
        },
        {
            "test_id": 4,
            "total": 100,
            "paid": 20, 
            "days_overdue": -3,
        },
        {
            "test_id": 5,
            "total": 100,
            "paid": 120, 
            "days_overdue": 3,
        },
    ]

    # Print the results and catch ValueError errors
    for test in testing_set:
        print(f"RESULT {test["test_id"]}")
        print(f"Total Amount: {test["total"]}")
        print(f"Paid Amount: {test["paid"]}")
        print(f"Days overdue: {test["days_overdue"]}")
        try:
            validate_invoice(test["total"], test["paid"], test["days_overdue"])
            print("The invoice is valid!")
            print()
        except ValueError as exc:
            print(f"Invalid invoice! {exc}")
            print()

# Run main() only if this file is executed directly
if __name__=="__main__":
    main()