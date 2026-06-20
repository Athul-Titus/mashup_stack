#stationary shop maagement system

import os
item = input("Enter an item to add :")
filename = "item.txt"
if not os.path.exists(filename):
    with open(filename,'w') as file:
        file.write(item +"\n")
else:
    with open(filename,'a') as file:
        file.write(item +"\n")      

print("The list of items :")        
with open(filename , "r") as file:
    print(file.read())