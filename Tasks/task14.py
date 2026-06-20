#Name game
import random 
import math

user_input = input("Enter the name of the invited guests(comma separated): ")


names = user_input.split(",")
names_list =[x.strip() for x in names ]


unique_names = list(set(names_list))    
random_name = random.choice(unique_names)
reversed_name = random_name[::-1]

totl_unique = len(unique_names)
sqrt_rounded = math.ceil(math.sqrt(totl_unique))

print("\n----Game Result---")
print(f"unique Names:  {unique_names}")
print(f"Selected Name: {random_name}")
print(f"Reversed Name: {reversed_name}")
print(f"Rounded square root of the total : {sqrt_rounded}")