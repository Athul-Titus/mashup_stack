#to find the sum of natural numbers upto num

num = int(input("Enter the digit: "))

if num < 0:
    print("Enter a positive number ")
else :
    sum = 0  
    while  (num >0 ) :
        sum += num
        num -= 1
    print("The sum is",sum)     
