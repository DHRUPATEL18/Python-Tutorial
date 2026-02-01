"""

--> Getters
It is in Python are methods that are used to access the values of an object's properties.
They are used to return the value of a specific property, and are typically defined using the @property decorator.

--> Setter
It is important to note that the getters do not take any parameters, and we cannot set the value through getter method.
For that we need setter method which can be added by decorating method with @property_name.setter

In conclusion, getters are a convenient way to access the values of an object's properties,
while keeping the internal representation of the property hidden.
This can be useful for encapsulation and data validation.

"""

class dp:
    def __init__(self, val):
        self.val = val

    def show(self):
        print(f"The value is : {self.val}")

    @property
    def num(self):
        return self.val

    @num.setter
    def num(self, new_val):
        self.val = new_val

obj = dp(18)
obj.show()
obj.val = 81
obj.show()