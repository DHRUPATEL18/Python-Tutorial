'''
Union = s1 ∪ s2
intersection = s1 ∩ s2
symmetric_difference = (s1 - s2) ∪ (s2 -s1) or (s1 ∪ s2) - (s1 ∩ s2)
'''


s1 = {1, 2, 5, 6}
s2 = {3, 6, 7}

print(s1.union(s2))
s1.update(s2) # --> all elements of Set s2 is added in set s1 and set s1 is update
print(s1, s2)

s1 = {1, 2, 5, 6}
s2 = {3, 6, 7}

print(s1.intersection(s2))
s1.intersection_update(s2) # --> common elements in set s2 and set s1 is not changed but other elements are remove in set s1
print(s1, s2)

ct = {"surat", "mumbai", "delhi" , "tokyo", "rio"}
ct2 = {"paris", "surat", "tokyo", "berlin"}
print(ct.symmetric_difference(ct2))
print(ct.isdisjoint(ct2)) # --> if interesection = 0  then it is disjoint set
print(ct.issuperset(ct2)) # --> ct2 all elements are in ct then it will be give true value
print(ct.issubset(ct2))

ct2.add("helsinki")
print(ct2)

# ct2.remove("surat2") # it will give an error bcz surat2 is not in ct2 set
# print(ct2)

ct2.discard("surat2")
print(ct2) # it will not give erroe even if surat2 isnot in ct2 set

# pop() it is poped last element of set and it can be anyone
# i = ct2.pop()
# print(ct2)
# print(i)

# use of del keyword you can delet entire set
# del ct2
# print(ct2)

# if you want to remove all elements in set so you can use clear keyword
# ct2.clear()
# print(ct2)

# cheak if iteam is exists in set

if "surat" in ct:
    print("Yes it is presented in set ct")
else:
    print("Is't in set ct")