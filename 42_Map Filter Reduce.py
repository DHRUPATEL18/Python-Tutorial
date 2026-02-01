"""
it is used to advances manipulation of the list,
and these are higher orderd function because of it is pass a fucntion in other one.
These are give function object if your not typecast
"""

# map function

def cube(x):
    return x*x*x

l = [1, 2, 3, 4, 5]

# Long way it is not recommend
# nl = []
# for i in l:
#     nl.append(cube(i))
# print("list :", l)
# print("cube if list :", nl)

nl = list(map(cube, l))
# nl = list(map(lambda x: x*x*x, l))
print("list :", l)
print("cube if list (map fun) :", nl)

# filter is used to filter the elements according given condition

def filter_fun(a):
    return a>=3
nl1 = list(filter(filter_fun, l)) # filter(predicate, iterable) --> predicate is give a boolean value
print("filter fun cnd x>=3 :",nl1)

# reduce function

from functools import reduce

sum = reduce(lambda x,y: x + y, l)
# Processe :
# [1, 2, 3, 4, 5]
# [3, 3, 4, 5]
# [6, 4, 5]
# [10, 5]
# 15
print("reduce fun :", sum)