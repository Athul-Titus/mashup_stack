#find the L.C.M of two numbers

def compute_lcm(x,y):
    if x>y:
        greater =x
    else:
        greater = y

    while(True):
        if((greater % x == 0 ) and (greater % y == 0)):
            lcm = greater
            break
        greater +=1
    return lcm

num1 = int(input("Enter the first digit: "))
num2 = int(input("Enter the Second digit: "))

print("The L.C.M is: ", compute_lcm(num1,num2))