#to check odd or Even
num = int (input("Enter the number to check: "))

if num  == 0:
    print(f"The number is zero")
elif num %2 == 0:    
    print(f"The number {num} is even")
else:
    print(f"The number {num} is odd")    