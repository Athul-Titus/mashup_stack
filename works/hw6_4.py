def sum_even_num(numbers):
    total = 0
    for num in numbers:
        if num % 2 == 0:
            total += num
    return total
input = input("Enter a list of numbers seperated by spaces :")
num_list=[int(num) for num in input.split()]
result =sum_even_num(num_list)
print("Sum of even numbers: ",result)


