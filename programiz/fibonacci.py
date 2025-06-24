#to print the fibonacci sequence

terms = int(input("How many Terms? "))

n1 , n2 = 0 ,1
count = 0

if terms < 0:
    print("Enter a positive Integr")

elif terms == 1:
        print(f"Fibpnacci sequence upto {terms}:")
        print(n1)
else:
      print("Fibonacci Series: ")
      while count < terms:
            print(n1)
            nth = n1 + n2        
            n1 = n2
            n2 = nth
            count += 1