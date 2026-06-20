class Animal:
    def __init__(self,animal,sound):
        self.animal =animal
        self.sound =sound
    print("Animals:")    
    def show_details(self):
        print(f" Animal = {self.animal}")
    def animal_sound(self):
        print(f"its sound is {self.sound}")

obj1=Animal("dog" , "Bow Bow")
obj1.show_details()  
obj1.animal_sound()
obj2 = Animal("cat","Meow meow")
obj2.show_details()  
obj2.animal_sound()