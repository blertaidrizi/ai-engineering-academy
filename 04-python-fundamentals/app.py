from rules import balance, status

def main():
    total_1, paid_1, days_1 = 8000, 3000, 12
    total_2, paid_2, days_2 = 5000, 5000, 7
    total_3, paid_3, days_3 = 5000, 5001, 7
    print("Remaining 1:", balance(total_1, paid_1))
    print("Status 1:", status(total_1, paid_1, days_1))
    print("Remaining 2:", balance(total_2, paid_2))
    print("Status 2:", status(total_2, paid_2, days_2))
    print("Remaining 3:", balance(total_3, paid_3))
    print("Status 3:", status(total_3, paid_3, days_3))

if __name__=="__main__":
    main()