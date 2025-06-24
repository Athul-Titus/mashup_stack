#operators 2

marks = int(input("Enter the Marks : "))
attendance = int(input("Enter the attendance percentage "))

passed = marks > 40 and attendance > 75
print("Is the student passed  : ", passed)