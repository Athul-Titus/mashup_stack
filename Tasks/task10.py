#Car rental company
class Vehicle():
    def __init__(self):
        pass  
    def rental_charge(self):
        print("the Rental charges for vehicle")
    
class car(Vehicle):
    def __init__(self):
        pass
    def rental_charge(self):
        print("The rental charge for car is 1000 rs per day")
class bike(Vehicle):
    def __init__(self):
        pass
    def rental_charge(self):
        print("The rental charge for bike is 800 rs per day")


def show_rental(vehicle):  
    vehicle.rental_charge()

car1 = car()
bike1 = bike()

show_rental(car1)
show_rental(bike1)
