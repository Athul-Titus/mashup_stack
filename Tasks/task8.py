#Tool for manage grocery
def add_item(item):
    new_item = input("Enter the item ")
    item.append(new_item)
    

def remove_last_item(item):
    item.pop()
    

def count_characters(items , index =0):
    if index == len(items):
        return 0
    return len(items[index]) + count_characters(items , index +1)


items = ["milk","bread","eggs"]
add_item(items)
print("List after adding : \n" , items)
remove_last_item(items)
print("List after removed: \n",items)
total_char = count_characters(items)
print("Total number of characters: ",total_char)

list(map(lambda a:print(f"items:{a}"),items))
    



