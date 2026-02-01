# in python, we can raise custom errors by using the raise keyword
# some time you need to stop program then you need to raise error ,   particuler thing do not in code so need to raise error

a = input("Enter Num between 1 to 10 : ")

if (a == 'quite'):
    print("I quit the game")
elif (int(a)<1 or int(a)>10):
    raise ValueError("Num is not in 1 to 10")
else:
    print(a)


'''
Defining Custom Exceptions
In Python, we can define custom exceptions by creating a new class that is derived from the built-in Exception class.

Here's the syntax to define custom exceptions:

class CustomError(Exception):
  # code ...
  pass
try:
  # code ...
except CustomError:
  # code...

This is useful because sometimes we might want to do something when a particular exception is raised. 
  For example, sending an error report to the admin, calling an api, etc.
'''