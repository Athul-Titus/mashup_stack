num1 = int(input("Enter the first number "))
num2 = int(input("Enter the second number "))
sum = num1 + num2 
print("The sum is : ", sum)
sub = num1 - num2
print("Subtraction :",sub)
mul = num1 * num2
print("Multiplication : ", mul)
dev = num1 / num2
print('Devision :',dev)
rem = num1 % num2
print("Remainder is :",rem)
if num1 > num2:
    print(f"the greater number is {num1}")
elif num1 == num2:
    print(f"{num1} and {num2} is equal")    
else:
    print(f"{num2} is greater")    