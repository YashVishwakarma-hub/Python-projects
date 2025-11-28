print("=== Tip Calculator === \n");

bill = float(input("Enter the total bill amount: $"));
tip_percent = float(input("Enter the tip_percent (e.g., 30 for 30%) = "));
person = int(input("How many people to check the bill = "));

bill_amount = bill * (tip_percent) // 100
total_bill = bill + bill_amount

print("The final total bill of the resturant = " + str(total_bill));