#Grocery Store

fruits = [ 'Apple' , 'Orange' ,  'Mango']
vegetables = ['carrot' , 'beans' , 'potato']
beverages = ['soda' , 'milk' , 'juice']
fruits.append('pineapple')
vegetables.insert(2, "Tomato")
beverages.pop()

inventory = [fruits , vegetables , beverages]
print("Inventory :",inventory)
print("Firs two fruits :",fruits[:2])
print("Last Vegetable :",vegetables[-1])
fruits_len = [len(fruit) for fruit in fruits ]
print("Length of the fruits : ",fruits_len)
print("Is water in beverages :","water" in beverages)

tuple_each = (fruits[0] ,vegetables[0], beverages[0])
print("Tuple of first Item : ",tuple_each)