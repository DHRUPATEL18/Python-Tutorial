"""
Access specifiers or access modifiers in python programming are used to limit the access of class variables and
class methods outside of class while implementing the concepts of inheritance

Types of access specifiers
    1.Public access modifier
        All the variables and methods (member functions) in python are by default public.
        Any instance variable in a class followed by the ‘self’ keyword ex. self.var_name are public accessed.

    2.Private access modifier
        By definition, Private members of a class (variables or methods) are those members which are only accessible
        inside the class. We cannot use private members outside of class.

        In Python, there is no strict concept of "private" access modifiers like in some other programming languages.
        However, a convention has been established to indicate that a variable or method should be considered private by
        prefixing its name with a double underscore (__).

    3.Protected access modifier
"""


# public
class Student:
    # constructor is defined
    def __init__(self, age, name):
        self.age = age               # public variable
        self.name = name             # public variable

a = Student(19, "DP")
print(a.age)
print(a.name)


# private

# class dp:
#     def __init__(self):
#         self.__name = "D H R U"  # private variable
#         self.__occ = "C O D E R"
#
# class patel(dp):
#     pass
#
# # Private members of a class cannot be accessed or inherited outside of class. If we try to access or to inherit
# # the properties of private members to child class (derived class). Then it will show the error.
#
# b = patel()
# print(b._patel__name)
# print(b._patel__occ)

class dp:
    def __init__(self, name, occ):
        self.__name = name  # private variable
        self.__occ = occ

b = dp("DHRU", "CODER")
print(b._dp__name)
print(b._dp__occ)


# protected

class pd:
    def __init__(self):
        self._n = "urhd"  # protecetd variable

    def _name(self):  # protected method
        print(f"My name is : {self._n}")

class dhru(pd):  #inherited class
    pass

c = dhru()
print(c._n)
c._name()

