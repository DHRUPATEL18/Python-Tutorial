"""
--> Python decorators are a powerful and versatile tool that allow to modify the behavior of the function and methods.
They are a way to extend the functionality of a function or method without modifying a source code.

it is a function that takes another as an argument and
returns a new function that modifies the behavior of the original function

"""
#
def greet(fx):
    def mfx():
        print("Good Morning Sir !!")
        fx()
        print("Have a Good Day !!")
    return mfx

@greet
def name():
    print("Hey, I am DHUR PATEL")

name()

# if we have argument then,

def h(f):
    def mf(*args, **kwargs):
        print("GOOD MORNING")
        f(*args, **kwargs)
        print("BYE BYE !!")
    return mf

@h
def add(a, b):
    print("A + B :", a + b)

add(81, 18)
# add(81, 18) #  it is give en error bcz, mf() and f()
