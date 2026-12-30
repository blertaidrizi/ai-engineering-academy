# Define a function that takes a price and a percentage (optional, default = 10) and returns the discounted price
def calculate_discount(price, percent = 10):
    """Returns the price after applying the specified discount"""

    # Check if both inputs are valid
    if price<0 and (percent<0 or percent>100):
        raise ValueError("Price cannot be negative and percentage should be a value between 0 and 100")

    # Check if the price value is valid
    if price<0:
        raise ValueError("Price cannot be negative")

    # Check if the percentage value is valid
    if percent<0 or percent>100:
        raise ValueError("Percentage should be a value between 0 and 100")

    return price - price*percent/100

# Main function
def main():
    # Testing set for each edge case 
    testing_set = [
        {
            "test_id": 1,
            "price": 200, 
            "percent": None,
        },
        {
            "test_id": 2,
            "price": 300, 
            "percent": 20,
        },
        {
            "test_id": 3,
            "price": 300, 
            "percent": -20,
        },
        {
            "test_id": 4,
            "price": -200, 
            "percent": 20,
        },
        {
            "test_id": 5,
            "price": -200, 
            "percent": -20,
        },
    ]

    # Print the results and catch ValueError errors
    for test in testing_set:
        print(f"RESULT {test["test_id"]}")
        print(f"Price: {test["price"]}")
        print(f"Percent: {"Default" if test["percent"] is None else test["percent"]}")
        try:
            if test["percent"] is None:
                print(f"Discounted Price: {calculate_discount(test["price"])}")
            else:
                print(f"Discounted Price: {calculate_discount(test["price"], test["percent"])}")
            print()
        except ValueError as exc:
            print(exc)
            print()


# Run main() only if this file is executed directly
if __name__=="__main__":
    main()