# Define a function that takes an integer and returns its square
def square(number: int) -> int:
    """Function that returns the square of a number"""
    return number**2

# Define the main function to test square() with three different values
def main():
    result_1 = square(0)
    result_2 = square(3)
    result_3 = square(-4)

    # Print the results
    print(f"Result 1 = {result_1}")
    print(f"Result 2 = {result_2}")
    print(f"Result 3 = {result_3}")

# Run main() only when this file is executed directly
if __name__=="__main__":
    main()