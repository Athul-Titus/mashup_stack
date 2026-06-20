#returns larger nb

def larger_number(a,b):
     if a > b:
         return a
     else:
         return b
num1=int(input("Enter the 1st numbers to check"))   
num2 = int(input("Enter the 2nd number to check")) 
print("The larger number is: " ,larger_number(num1,num2) )
     
