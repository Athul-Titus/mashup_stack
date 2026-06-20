#grade checker

mark = int(input("Enter the mark (o-100): "))
if mark >100:
    print("invalid input Try again... ")
elif mark >= 90:
    print("grade :- A")
elif mark>=75:
    print("grade:- B")
elif mark>=60:
    print("grade:- c")
elif mark>=40:
    print("grade:- D")
elif mark<40:
    print("grade:- F")
else:
    print("Invalid input Try again...")     
