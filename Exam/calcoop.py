#calculator program using OOP

class calculator:
    def add(self,a,b):
        return a + b
    
    def subtract(self,a,b):
        return a - b
    
    def multiply(self,a,b):
        return a*b
    
    def divide(self,a,b):
        if b!=0:
            return a / b
        else:
            return "Cannot divide by Zero"
        
calc = calculator()
try:
    x=int(input("Enter the first number: "))
    y=int(input("Enter the second number: "))
except ValueError:    
    print("Invalid input,Enter a digit")
while True:
    print("Menu")
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.division")   
    print("5.Exit")
    choice =int(input("Enter your choice (1-5): "))
    if choice == 5:
        print("Exiting Calculator...")
        break

    if choice == 1:
        print("Addition: ",calc.add(x,y))
    elif choice == 2 :   
        print("Subtraction: ",calc.subtract(x,y))
    elif choice == 3:    
        print("Multiplication: ",calc.multiply(x,y))
    elif choice == 4:    
        print("Division: ",calc.divide(x,y))
    else:
        print("Invalid input")    