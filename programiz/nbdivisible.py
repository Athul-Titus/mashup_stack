#find numbers divisible by another number

my_list = [12,65,54,39,102,339,221]
num = int(input("Enter the number to check: "))

result = list(filter(lambda x : (x % num ==0 ),my_list))

print("Numbers divisible by 13 are: ",result)