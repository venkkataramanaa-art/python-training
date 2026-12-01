balance = float(input("Enter account balance: "))
age = int(input("Enter account age in years: "))
defaulter = input("Are you a defaulter? (yes/no): ")

if balance > 50000 and age >= 2 and defaulter == "no":
    print("Eligible for Special Interest")
else:
    print("Not Eligible for Special Interest")
