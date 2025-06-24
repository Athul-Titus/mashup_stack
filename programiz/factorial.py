#to find the factorial of a number
num = int(input("Enter the Number to find the factorial: "))
fact =1

if num <0:
    print("Factorial does not exist for negative numbers")
elif num == 0:
    print("The factorial of {num} is 1")
else:
    for i in range(1,num+1):
        fact = fact *i        
    print(f"The factorial for the {num} is {fact}")    