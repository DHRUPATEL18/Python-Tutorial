"""
it is an anonymous function (lambda function), and it is a small function without a name it is required for
short period fo time, they are commonly used as arguments to higher-order function such as map(), filter() and reduce()
it is also used to pass function in another function.
"""
# Simple Way to create for a small function

# def multibyself(x):
#     return x*x
# print(multibyself(18))

# Lambda Function

multibyself = lambda x: x*x # it is a return value --> x*x
print(multibyself(18))

avg = lambda x,y: (x+y)/2
print(avg(18,81))

def ab(a, b):
    return 18 + a(b)
print(ab(lambda z: z*z,2)) # here  a = (z = 2) & b = (2)