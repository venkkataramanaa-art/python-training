maths = int(input("Enter Maths mark: "))
science = int(input("Enter Science mark: "))
english = int(input("Enter English mark: "))

average = (maths + science + english) / 3

if maths >= 80 and science >= 80 and average >= 85:
    print("Eligible for Scholarship")
else:
    print("Not Eligible for Scholarship")
