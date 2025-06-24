#sets
python = {"Arjun" , "Adithya","Amal"}
ds = {"Amala ", "Olivia" , "Athul" , "Renju" , "Arjun"}

python.add("Manoj")
ds.remove("Renju")
print('The Students are : ')
for x in python:
    print(x)

for x in ds:
    print(x)  

print("\nStudents in python and not in ds :",python - ds)     

print("\nThe Combined list : ",python.union(ds))