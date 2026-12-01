n = int(input("Enter a four-digit number: "))

first = n // 1000
last = n % 10

total = first + last

print("First Digit:", first)
print("Last Digit:", last)
print("Sum:", total)

if total % 2 == 0:
    print("Even")
else:
    print("Odd")
