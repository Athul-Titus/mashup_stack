import random
apple = 15.5
orange = 20
grape = 10.25

totalvol = apple + orange + grape
print("Total volume is ",totalvol)
totvol_int = int(totalvol)
print("The integer value is ",totvol_int)
totvol_str = str(totalvol)
print("The string value is " , totvol_str)
bonus = random.randrange(5,10)
finaltotal = apple + orange + grape + bonus
print("The additional bonus litres is " ,bonus )
print("the final total  including the bonus litre = ", finaltotal)