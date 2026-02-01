"""
When a class derives from another class. The child class will inherit all the public and protected properties and
methods from the parent class. In addition, it can have its own properties and methods,this is called as inheritance.

Types of inheritance:
    1.Single inheritance
    2.Multiple inheritance
    3.Multilevel inheritance
    4.Hierarchical Inheritance
    5.Hybrid Inheritance
"""

class emp:
    def __init__(self, name , id):
        self.name = name
        self.id = id

    def show(self):
        print(f"Emp Name is {self.name}, idNo. is {self.id}")

obj = emp("DHRU", 18)
obj.show()

# now, we are inherit this emp class it means to extend this class by another class

class programmer(emp):
    def show_Details(self):
        print("Work Space : Python")

# obj1 = emp("DP", 81)
# obj1.showDetails()
# it is give en error bcz, here emp class have not show_Details method.

obj1 = programmer("DP", 81)
obj1.show()
obj1.show_Details()