#to find the year is leap  year or not
year = int(input("Enter the year to check: "))

if (year %4 == 0 and year % 100 != 0) or (year % 400 ==0):
    print(f"The Year {year} is leap year ")
else:
    print(f"the Year {year} is not a leap year")    