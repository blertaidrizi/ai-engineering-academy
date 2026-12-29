# List of invoice amounts
invoice_amounts = [1200, 450, 890, 1250, 3200, 780, 1500, 2100, 5600, 95, 6700, 1340, 2250, 890, 17500]
# The testing empty input list
test_invoice_amounts = []

# A loop to go through each configuration
for config in [invoice_amounts, test_invoice_amounts]:
    # Initialize the filtered_invoice_amounts and filtered_total with empty list and 0 respectively. 
    # They will accumulate the values in the loop if the condition is satisfied.
    # These are declared and initialized inside the loop because we need a fresh start through each configuration
    filtered_invoice_amounts = []
    filtered_total = 0    

    # For display purposes we check with which configuration we are working with to display the appropriate message or title
    if config==invoice_amounts:
        print(f"Configuration: Invoice Amounts {invoice_amounts}")
    else:
        print(f"Configuration: Test Invoice Amounts (empty list)")

    # Loop that goes through each item of the configuration
    for invoice in config:
        # We check if the invoice is larger than 5000, in which case we append it to the filtered list and also add it to the filtered total.
        if invoice>5000:
            filtered_invoice_amounts.append(invoice)
            filtered_total+=invoice

    # Summary
    print("Summary: ")
    print(f"Filtered invoice amounts: {filtered_invoice_amounts}")
    print(f"Filtered invoice amounts total: {filtered_total}")
    print("")

