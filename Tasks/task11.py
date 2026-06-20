#User account System
from abc import ABC , abstractmethod
class user(ABC):
    def __init__(self,name, join_year):
        self.name =  name
        self.join_year = join_year

    def year_in_platform(self):
        return 2025 - self.join_year  
    
    def user_info(self):
        print(f"name : {self.name}")
        print(f"Role : {self.role()}")
        print(f"Number of Years using this platform : {self.year_in_platform()}")

class customer(user):
    def role(self):
        return "Customer"

class vendor(user):
    def role(self):
        return "vendor"          
    
c1 = customer("Athul" , 2019)
v1 = vendor("allen", 2018) 

c1.user_info()
v1.user_info()