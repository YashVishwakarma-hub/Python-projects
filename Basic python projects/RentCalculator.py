rent = int(input("Enter your cost of Rent per month ="))
food = int(input("Enter your own cost of food per month ="))
electricity_bill = int(input("Enter your cost of electricity bill per month ="))
charge_per_unit = int(input("Enter your cost of charge per unit ="))

Total_bill = electricity_bill * charge_per_unit
output = ( food + rent + Total_bill) // 3
print("Your total bill is =", output);