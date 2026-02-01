'''
Tuples are ordered collection of data items, They store multiple items in a single variable
--> It is same like lists but they are Immutable
--> index is start form 0 to n, and also you can give negative index to -n to -1.
'''

tuple1 = (91, 37, 84, 75, 67, 70, False, "DP18")
print(len(tuple1))
print(type(tuple1))
print(tuple1)
print(tuple1[0])
print(tuple1[-4]) # Negative to positive --> Lenght of tuple - negative index ex.. here len is 8 and index is -4 then 8-4 = 4 is your positive index
print(tuple1[-3]) # print(tuple[len(tuple)-3])

print(tuple1[:5]) # first index value is by default is 0 if you donot give value as well as end and jumpindex value
print(tuple1[1:8:2]) # listname = [ start : end : jumpIndex ]

if 70 in tuple1:
    print("yess")
else:
    print("noooo")


# Silcing in index function for tuple
t1 = (70, 37, 84, 75, 67, 70, 84, 70)
print(t1.index(70)) # first occurrence but here too many '70' in tuples so you need silcing of it
print(t1.index(70, 3, 6)) # it give first occurrence between index number 3 to 6


# Manipulating Tuples
countries = ("IND", "AUS", "ENG", "SA", "NZ")
print(countries)
temp = list(countries)
temp.append("PAK")       #add item
temp.pop(3)                 #remove item
temp[2] = "AFK"         #change item
countries = tuple(temp)
print(countries)



print()
print()
print()


tuple2 = ( 71, 72, 75, 74, 73, 70)
print("My tuple :", tuple2)
print("index :", tuple2.index(70))
print("count :", tuple2.count(70))
print("len :", len(tuple2))
print("min :", min(tuple2))
print("max :", max(tuple2))
print("sum :", sum(tuple2))
print("sorted :", sorted(tuple2))
print("Accessing Values :",tuple2[1:4])
print("Because of using del function so the code will give error if you tuple after del tuple")
# my_tuple = (1, 2, 3, 4, 5)
# del my_tuple
# print(my_tuple)