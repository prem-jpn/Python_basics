year = int(input("Enter a year: "))
while year > 0:
    if (year % 400 == 0):
        print(year, "is a Leap Year")
    else:
        print(year, "is NOT a Leap Year")
    break
