#Display power of 2 using Anonymous Function

terms = int(input("How many terms? "))

result = list(map(lambda x : 2 ** x, range(terms) ))
print("The total terms are: ",terms)
for i in range(terms):
    print(f"2 raised to power {i} is {result[i]}")
