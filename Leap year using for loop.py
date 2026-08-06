year = int(input("Enter a year: "))

for i in range(1):
    if (year %4==0 and year %100 !=0):
        print(year, "is a Leap Year")
    else:
        print(year, "is NOT a Leap Year")
