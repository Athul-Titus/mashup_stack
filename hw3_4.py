num = (10,20,30,20,40,50,20)
print('20 apperas :', num.count(20),"times")

print("Index of 40 :", num.index(40))

print("Tuple items :")
for i in num:
    print(i)

num_list = list(num) 
num_list.append(60)
print("List After adding 60 :",num_list)   