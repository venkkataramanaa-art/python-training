experience = int(input("Enter experience: "))
rating = int(input("Enter performance rating: "))
attendance = float(input("Enter attendance percentage: "))

if experience >= 5 and rating >= 8 and attendance >= 90:
    print("Bonus Eligible")
else:
    print("Bonus Not Eligible")
