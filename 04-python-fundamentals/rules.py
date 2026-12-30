# Example 20

def balance(total, paid):
    if total<0 or paid<0 or paid>total:
        raise ValueError("Invalid payment amounts")
    return total - paid

def status(total, paid, days_overdue):
    if days_overdue<0:
        raise ValueError("Invalid overdue days")
    remaining = balance(total, paid)
    if remaining==0:
        return "PAID"
    return "OVERDUE" if days_overdue>0 else "UNPAID"