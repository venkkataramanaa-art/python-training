amount = float(input("Enter bill amount: "))

if amount > 10000:
    discount = 20
elif amount > 5000:
    discount = 10
elif amount > 2000:
    discount = 5
else:
    discount = 0

final_bill = amount - (amount * discount / 100)

print("Discount:", discount, "%")
print("Final Bill:", final_bill)
