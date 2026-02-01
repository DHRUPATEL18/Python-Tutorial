"""
The dir() function returns a list of all the attributes and methods (including dunder methods) available for an object.
It is a useful tool for discovering what you can do with an object.
"""

x = [1, 2, 7, 0, 3]
print(dir(x))

"""
The __dict__ attribute returns a dictionary representation of an object's attributes. 
It is a useful tool for introspection.
"""


class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


p = person("Dhru", int(18))
print(p.__dict__)

"""
The help() function is used to get help documentation for an object, including a description 
of it's attributes and methods.
"""

help(str)
help(person)
