# is --> compare to exact location iin memory
# == --> compare to values

a = 4
b = "4"

print(a is b)
print(a == b)

a1 = [4, 0, 7, 0, 3]
b1 = [4, 0, 7, 0, 3]

print(a1 is b1)
print(a1 == b1)

a2 = 5  # Python automatically allocate same memory location of a2 and b2 variable
b2 = 5  # it is same act in tuple, string as well immutable data type

print(a2 is b2)
print(a2 == b2)
