#print using functions
def first_func():
    second_func("Hi")

def second_func(msg1):
    third_func(msg1, "Athul")

def third_func(msg1, msg2):
    print(msg1, msg2, "Good Evening")

first_func()
