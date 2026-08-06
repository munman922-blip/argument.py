def total_calculation(bill,percentage):
    tip=bill*percentage/100
    total=tip+bill
    return total
paid=float(input("What was your bill of your order?"))
tipped_percent=float(input("Enter tip percentage" "%"))
total_amount=total_calculation(paid,tipped_percent)
print("Your total bill is",total_amount)

