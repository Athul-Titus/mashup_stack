#website
from abc import ABC, abstractmethod

class User(ABC):
    def __init__(self, name, account_year):
        self.name = name
        self.account_year = account_year

    def account_age(self):
        return 2025 - self.account_year
    
    @abstractmethod
    def get_role(self):
        pass

class Admin(User):
    def get_role(self):
        return "Admin"

    def __str__(self):
        return f"[Admin] {self.name} has been managing for {self.account_age()} years."

class Guest(User):
    def get_role(self):
        return "Guest"
    def __str__(self):
        return f"[Guest] {self.name} has been visiting for {self.account_age()} years."
    
admin = Admin("Athul", 2019)
guest = Guest("Ravi", 2023)

print(f"Role: {admin.get_role()}")
print(f"Account Age: {admin.account_age()}")
print(admin)  

print(f"Role: {guest.get_role()}")
print(f"Account Age: {guest.account_age()}")
print(guest) 
