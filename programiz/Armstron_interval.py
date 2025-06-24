#print all armstrong numbers in an interval

lower = int(input("Enter the lower limit: "))
upper = int(input("Enter the upper limit: "))

print(f"The Armstrong numbers between {lower} and {upper} are: ")
for num in range(lower,upper+1):
    order = len(str(num))
    sum = 0
    temp = num

    while temp > 0:
        digit = temp % 10
        sum += digit ** order
        temp//=10
    if num == sum:
        print(num)    