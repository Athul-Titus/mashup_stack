#to check the number is armstrong or not

num = int(input("Enter the number to check: "))
sum = 0

temp = num
while temp >0:
    digit = temp %10
    sum += digit **3
    temp //= 10

if num == sum:
    print(f"{num} is an Armstrong Number") 
else:
    print(f"{num} is not an Armstrong number")       