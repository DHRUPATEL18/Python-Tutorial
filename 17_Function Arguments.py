'''
 Argument type -->
 1>. Default argument
 2>. Keyword argument
 3>. Variable length argument
 4>. Required argument
'''


# Default argument
def avg(a = 1, b = 8): #if you give any value by calling function then default value is orverided like as --> avg(3, 4) ans is 4
    print("Avg is :", (a+b)/2)
avg()
avg(3,5) # you can give only one value if you want other one is capture by default value


# Keyword argument --> We can provide argument with key = value, this way the interpreter recognizes the arguments byparameters name (order doesn't matter)
def info(fname, lname , mname):
    print(fname, lname, mname)
info(lname="Patel", fname="Dhru", mname="Dharmeshbhai")


# Required argument
# -->  In case we don't pass the arguments with a key = value,
# then it is necessary to pass the arguments in the correct orders, and it is match with actual function definition
def sum(a, b, c = 18):
    print(a+b+c)
sum(1,2) # 1 -> a , 2 -> b, c is alredy have value in function, and it is not mandatory to assign value in function calling

# Variable length argument
# --> While creating a function, pass a * before the parameters name while defining the function.
# the function accesses the arguments by processing them in the form of tuple & dictionary
def sum2(*num): # Tuple type
    # print(type(num))
    sum = 0
    for i in num:
        sum = sum + i
    # return 18 --> if you give two or more return function than upper one is executed and other one isn't executed
    return sum

c = sum2(1,2,3,4,5,6,7,8,9,10) # you can give value in calling functino that you want
print("Sum fo this number is :", c)

def name(*name): # Tuple type
    print("Hey,", name[0], name[1])
name("DHRU", "PATEL")

def name2(**name): # Dictionary type
    # print(type(name))
    print("Hello,", name["fname"], name["lname"])

name2(fname="DHRU", lname="PATEL")