#Mini lucky draw system
import random
import math
user_input = input("Enter the name of the customers who have placed orders today(comma separated): ")

names = user_input.split(",")
names_list = [x.strip() for x in names]

unique_names = list(set(names_list))
random.shuffle(unique_names)
selected_names = random.choices(unique_names,k=2)

reversed_names = [name[::-1] for name in selected_names]

totl_uniquenames = len(unique_names)
sqrt_rounded =round(math.sqrt(totl_uniquenames))

print(f"\n--Lucky Draw Result--")
print(f"Unique Customers: {unique_names}")
print(f"Selected Customers: {selected_names}")
print(f"Reversed Selected: {reversed_names}")
print(f"Rounded square root of total unique customers: {sqrt_rounded}")