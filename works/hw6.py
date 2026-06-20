#bakery items tracker

sold_items = []

def add_items(item_list):
    item_list.append("cake")
    item_list.append("bread")
    item_list.append("cookie")
    item_list.append("muffin")

def remove_item(item_list):
    if item_list:
        item_list.pop()    

def count_letters(items , index = 0):
    if index == len(items):
        return 0
    return len(items[index])+count_letters(items,index +1)

add_items(sold_items)
remove_item(sold_items)

print("Items sold today: ", sold_items)
print("Total letters used :",count_letters(sold_items))
    

