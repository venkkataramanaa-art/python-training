amount = float(input("Enter purchase amount: "))
premium = input("Are you a premium member? (yes/no): ")

if amount > 999 or premium == "yes":
    print("Free Delivery")
else:
    print("Delivery Charges Apply")
