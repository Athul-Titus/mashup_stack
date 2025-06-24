nums = list(range(10,101,10))
print("List is :" ,nums)
print("First 3 element :",nums[:3])
nums.append(55)
print("After Appending 55",nums)

nums.insert(2,25)
print("After inserting :", nums)

nums.remove(70)
print("After removing :", nums)