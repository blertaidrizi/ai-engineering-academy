# Import csv for reading CSV files and Path for working with file paths
import csv 
from pathlib import Path

# Create a Path object pointing to invoices.csv in the parent directory's data folder
path = Path("../data/invoices.csv")

# Open the CSV file for reading and automatically close it when the block ends
with path.open("r", encoding="utf-8-sig", newline="") as source:
    # Iterate through the CSV rows, representing each row as a dictionary
    for row in csv.DictReader(source):
        # Print the Invoice ID and Remaining Balance which we find by subtracting the paid amount from total amount
        print(f'Invoice ID:{row["invoice_id"]} | Remaining Balance: {int(row["total_amount"])-int(row["paid_amount"])}')