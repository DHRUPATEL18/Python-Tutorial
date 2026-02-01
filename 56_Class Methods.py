"""
A class method is a type of method that is bound to the class and not the instance of the class. In other words,
it operates on the class as a whole, rather than on a specific instance of the class. Class methods are defined using
the "@classmethod" decorator, followed by a function definition. The first argument of the function is always "cls,"
which represents the class itself.

"""

class infocmp:
    company = "Microsoft"

    def __init__(self):
        self.name = None

    def show(self):
        print(f"Hey, I am {self.name} from {self.company}.")

    # def changecmpname(self, newcmp):  # it is not class method, in this one first argument it is an instance
    #     self.company = newcmp

    @classmethod  # this decorated is used to class method and, it is change original class variable that is company
    def changecmpname(cls, newcmp):
        cls.company = newcmp

e1 = infocmp()
e1.name = "Dhru"
e1.show()
e1.changecmpname("Tesla")
e1.show()
print(infocmp.company)
