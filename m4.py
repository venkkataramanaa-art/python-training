balance = 10000
amount = int(input("Enter withdrawal amount: "))

if amount > 0 and amount <= balance and amount % 500 == 0:
    print("Withdrawal Possible")
else:
    print("Withdrawal Not Possible")
