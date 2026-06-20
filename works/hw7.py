#fitness center
class Employee:
    def __init__(self, name, role):
        self.name = name
        self.role = role

    def display(self):
        print(f"Name: {self.name}")
        print(f"Role: {self.role}")


class Trainer(Employee):
    def __init__(self, name, role, specialization):
        Employee.__init__(self, name, role)
        self.specialization = specialization

    def display(self):
        Employee.display(self)
        print(f"Specialization: {self.specialization}")


class YogaInstructor(Employee):
    def __init__(self, name, role, yoga_style):
        Employee.__init__(self, name, role)
        self.yoga_style = yoga_style

    def display(self):
        Employee.display(self)
        print(f"Yoga Style: {self.yoga_style}")


class MultiTrainer(Trainer, YogaInstructor):
    def __init__(self, name, role, specialization, yoga_style):
        Employee.__init__(self, name, role)
        self.specialization = specialization
        self.yoga_style = yoga_style

    def display(self):
        Employee.display(self)
        print(f"Specialization: {self.specialization}")
        print(f"Yoga Style: {self.yoga_style}")


emp = Employee("Alice", "Receptionist")
trainer = Trainer("Bob", "Gym Trainer", "Weight Training")
yoga = YogaInstructor("Clara", "Yoga Instructor", "Hatha Yoga")
multi = MultiTrainer("David", "Senior Trainer", "CrossFit", "Vinyasa")


print("\n Employee ")
emp.display()

print("\n Trainer")
trainer.display()

print("\n Yoga Instructor")
yoga.display()

print("\nMultiTrainer")
multi.display()
