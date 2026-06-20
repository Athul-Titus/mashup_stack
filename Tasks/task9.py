#Company manage system

class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def show_details(self):
        print(f"Name : {self.name}\t Age : {self.age}")

class Employee(Person):
    def __init__(self):
        self.id = id
    def show_details(self):
        super().show_details()
        print(f"id : {self.id}") 

class PartTime(Person):
   def __init__(self,hours):
       self.hours = hours
            
   def show_details(self):
       super().show_details()
       print(f"Hours: {self.hours} ")
        
class Consultant(Employee , PartTime):
    def show_details(self):
        super().show_details()
        print(f"Project Name : {self.project}")
    

s1 = Consultant()
s1.name="Arya"
s1.age = 25
s1.id = 1192620323
s1.hours = 8
s1.project = "CodeX"
s1.show_details()

        