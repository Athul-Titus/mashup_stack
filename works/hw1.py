#GROCERY STORE
import random

price_rice = 45
price_sugar = 40
price_oil = 130

qty_rice = 3
qty_sugar = 2.5
qty_oil = 1.8

tot_rice = price_rice * qty_rice 
tot_sugar = price_sugar * qty_sugar
tot_oil = price_oil * qty_oil
print("Total price for the rice is " , int(tot_rice))
print("Total price for sugar is  ", int(tot_sugar))
print("Total price for the oil is ", int(tot_oil))

tot_intbill = int(tot_rice + tot_sugar + tot_oil)
tot_strbill = str(tot_rice + tot_sugar + tot_oil)

print("The  total bill as integer is ", tot_intbill)
print("The  total bill as string is ",tot_strbill)

del_charg = random.randrange(5,10)
finalbill =  tot_intbill + del_charg
print("The delivery charge is ",del_charg)
print("The final bill is ",finalbill)