l = [71, 29, 73, 34, 54, 69, 70]
print(l.index(70)) # give index of spacific element
print(l.count(70)) # count same element in the list
print(l)
l.append(8) # add element at the end of the list
print(l)
l.sort() # sorting elements in ascending order --> l.sort(reverse=True) it is print list in Descending order
print(l)
l.reverse()
print(l) # reversing all elements in list
l.clear() # clear all elemets in list
print(l)

# l = [1, 2, 3, 4, 5, 6]
# m = l --> here m is not l but m is refrence of l
# m[0] = 0 --> so by refrence of l m[0] it is l[0] --> l[0] != 1 but it is l [0] == 0
# print(m)

l1 = [11, 45, 18, 7, 73]
l1.insert(1, 899) # --> 899 is added in l1 list at index 1
print(l1)

m1 = ["DHRU", "PATEL"]
l1.extend(m1) # list m1 is added in the end of the list l1, here l1 is changed
print(l1)

c = l1 + m1  # concatenating of two list, and both list arenot change
print(c)

l3 = ['apple', 'banana', 'cherry', 'mango' ,'apple']
print(l3)
l3.remove('apple') # removes the first occurrence of the element with the specified value.
print(l3)
l3.pop(1) # removes the index element that your enter at the specified position.
print(l3)