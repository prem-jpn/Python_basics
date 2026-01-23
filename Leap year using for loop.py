year = int(input("Enter a year: "))

for i in range(1):
    if (year % 400 == 0):
        print(year, "is a Leap Year")
    else:
        print(year, "is NOT a Leap Year")
