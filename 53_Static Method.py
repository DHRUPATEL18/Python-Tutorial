"""
Static methods in Python are methods that belong to a class rather than an instance of the class.
They are defined using the @staticmethod decorator and do not have access to the instance of the class (i.e. self).
They are called on the class itself, not on an instance of the class. Static methods are often used to create
utility functions that don't need access to instance data.
"""

class maths:
    def __init__(self, num):
        self.num = num

    def add_num(self, n):
        self.num = self.num + n

    @staticmethod  # Static method do not need to any instance method or variables
    def sum(a, b):
        return a + b

obj = maths(9)
obj.add_num(9)
print(obj.num)

print(obj.sum(76, 1))
print(maths.sum(77, 23))
