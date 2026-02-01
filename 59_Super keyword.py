"""
The super() keyword in Python is used to refer to the parent class. It is especially useful when a class inherits
from multiple parent classes and you want to call a method from one of the parent classes.

When a class inherits from a parent class, it can override or extend the methods defined in the parent class.
However, sometimes you might want to use the parent class method in the child class.
This is where the super() keyword comes in handy.
"""

# class ParentClass:
#     def Parent_method(self):
#         print("It is a parent class")
#
# class ChildClass(ParentClass):
# #     def Parent_method(self):
# #         print("Dhru")
# #         super().Parent_method()
#     def Child_method(self):
#         print("It is a child class")
#         super().Parent_method()
#
# obj = ChildClass()
# obj.Child_method()
# obj.Parent_method()

class Employee:
  def __init__(self, name, id):
    self.name = name
    self.id = id

class Programmer(Employee):
  def __init__(self, name, id, lang):
    super().__init__( name, id)
    self.lang = lang

dp = Employee("dp", "70")
dhru = Programmer("Dhru", "73", "Python")
print(dhru.name)
print(dhru.id)
print(dhru.lang)
