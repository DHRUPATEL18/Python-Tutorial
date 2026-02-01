'''
 1> Built Functions --> min(), max(), len(), type(), range(), dict(), list(), tuple(), set(), print() etc....
 2> User defined function --> create using 'def' keyword
'''

# Syntax of Function
# def Fun_name(Parameters....):
#    Some code

print("1st Example -->")
def Geomean(a, b):
    if(b<a):
        print(b ,"is Greater than", a)
    else:
        print(a, "is Greater or Equal to", b)
    Ans = a + b
    print("Sum of", a, "+", b, "is :", Ans)

# Geomean(18, 76)
# Geomean(9, 1)

c = 5
d = 6
Geomean(c, d)

def fun(a, b):
    pass # pass is used in function to write function content whenever you want
a = 0
b = 1

print()
print("2nd Example -->")
def name(Fname, Lname):
    print("Hello,", Fname, Lname)

name("DHUR", "PATEL")