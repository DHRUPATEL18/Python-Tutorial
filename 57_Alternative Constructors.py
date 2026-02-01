"""
there are times when you may want to create an object in a different way, or with different initial values,
than what is provided by the default constructor. This is where class methods can be used as alternative constructors.

A class method belongs to the class rather than to an instance of the class. One common use case for class methods as
alternative constructors is when you want to create an object from data that is stored in a different format,
such as a string or a dictionary.
"""
class emp:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @classmethod
    def str(cls, str):
        return cls(str.split("-")[0], str.split("-")[1])

e = emp("Dhru", 77)
print(e.name)
print(e.salary)

# That not recommend way
data = "Dhru-77"
# e1 = emp(data.split("-")[0], data.split("-")[1])
# print(e1.name)
# print(e1.salary)

e1 = emp.str(data)
print(e1.name)
print(e1.salary)

class person:
    def __init__(self, n, a):
        self.name = n
        self.age = a

    def show(self):
        print(f"Name : {self.name}\nAge : {self.age}")


    @classmethod
    def f(cls, str):
        name, age = str.split(",")
        return cls(name, int(age))

p = person.f("Dhru, 18")
p.show()