"""
Method Overriding is a powerful feature in OOPS that allows you to redefine a method in base class.
When you create an instance of the derived class and call the overriden method.
"""

class shape:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def area(self):
        return self.x * self.y

class circle(shape):
    def __init__(self, radius):
        self.radius = radius
        super().__init__(radius, radius)

    def area(self):
        return 3.14 * super().area()

    # def area(self):
    #     return 3.14 * self.radius * self.radius


# o = shape(77, 101)
# print(o.area())

obj = circle(5)
print(obj.area())
