"""
A constructor is a special method in a class used to create and initialize an object of a class.
There are different types of constructors. Constructor is invoked automatically when an object of a class is created.
"""
class person:
    # def __init__(self):
    #     print("Hay I am a default construct")

    def __init__(self, n, o):
        print("Hey I am a parameterize constructor")
        self.name = n
        self.occupation = o

    def info(self):
        print(f"{self.name} is a {self.occupation}")

# a = person()
# it is give an error bcz here n, o parameter does not pass

# a = person(1, 2, 3) it is also give an error bcz here you are passed 4 parameter but there are 3 argument is
# 1, 2, 3 and another argument 1 is self that is automatically passed by self

a = person("DHRU", "YOUTUBER")
a.info()
b = person("DP18", "PROGRAMMER")
b.info()
