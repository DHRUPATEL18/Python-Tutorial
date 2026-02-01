'''
Lists are ordered collection of data items, They store multiple items in a single variable
--> Mutable
--> index is start form 0 to n, and also you can give negative index to -n to -1.
'''

l = [70, 73, 18]
print(type(l))
print(l)
print(l[0])

l2=["DHRU", 18, "PATEL", True, False] # --> strings, numeric & boolean
print(l2[-4]) # Negative to positive --> Lenght of list - negative index ex.. here len is 4 and index is -4 then 4-4 = 0 is your positive index
print(l2[-3]) # print(l2[len(l2)-3])

print(l2[:3]) # first index value is by default is 0 if you don't give value as well as end and jumpindex value
print(l2[1:4:2]) # listname = [ start : end : jumpIndex ]

if 18 in l2:
    print("yes")
else:
    print("no")

# same things applies for strings as well !!
# if "RU" in "DHRU":
#     print("ture") --> output is ture

# List comprehension

list1 = [i for i in range(5)]
print(list1)
list2 = [i*i for i in range(5)] # you can give any type of equation
print(list2)
list3 = []
for i in range(10):
    if i % 2 == 0:
        list3.append(i * i)
print(list3)

names = ["DHRU", "PATEL", "DP", "PP", "DD"]
namesO = [item for item in names if "P" in item]
print(namesO)

names = ["DHRU", "PATEL", "DP", "PP", "DD"]
namesO = []
for item in names:
    if len(item) <= 2:
        namesO.append(item)
print(namesO)

print()
print()
print()

list_methods = ['Virat', 18, 'MS', 7, 'sachin', 10, 'DP', 700, 'Kholi']
print("append method :", list_methods)
print("count method :", list_methods.count(7))
list_methods.clear()
print("clear method :", list_methods)
fruits = ['apple', 'banana', 'cherry']
fruits.insert(0, 'pineapple')
print("insert method :", fruits)
print("pop method :", fruits.pop(), "-->", "List after pop():", fruits)
fruits2 = ['orange', 'grape']
fruits.extend(fruits2)
print("extend method :",fruits)
Games = ['GTA V', 'VALORANT', 'MINECRAFT', "BGMI"]
Games.sort()
print("sort method :", Games)
Games.remove('MINECRAFT')
print("remove method :", Games)
Games.reverse()
print("reveres method :", Games)
print("min method :", min([7, 75, 70, 37, 83]))
print("max method :", min([7, 75, 70, 37, 83]))