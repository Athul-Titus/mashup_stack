# To check the number is prime or not
num = int(input("Enter the number to check:  "))
flag = False
if num == 0 or num ==1:
    print(f"The number {num} is not a prime number")
elif num >1 :
    for i in range (2,num):
        if num % i == 0:
           flag = True
           break
if flag:
         print(f"The number {num} is not a prime number")         
else:
         print(f"The number {num} is a prime number")       