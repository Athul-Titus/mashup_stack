#password checker

crct_pass = "admin123"
while True:
    password =  input("Enter the password")
    if password == crct_pass:
        print("Acess Granted")
        break
    else:
        print("Incorrect Password ! Try Again..") 
