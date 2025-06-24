#To find the largest of 3 numbers

num1 = int(input("Enter the First number: "))
num2 = int(input("Enter the Second number: "))
num3 = int(input("Enter the third number"))


if (num1 >= num2) and (num1 >= num3):
    print(f"The greatest number is : {num1}")
elif(num2 >= num1) and (num2 >= num3):
    print(f"The greatest number is : {num2}")
else:
    print(f"The greatest number is : {num3}")        