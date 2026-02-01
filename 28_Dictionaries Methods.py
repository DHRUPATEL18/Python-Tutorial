d1 = {18:81, 37:73, 7:70, 67:76}
d2 = {12:21, 34:43, 99:99}

d1.update(d2)
print(d1)
d1.pop(67) # it is popped 67 key in dictionary d1
print(d1)
d1.popitem() # it is automatically popped last key pair in dictionary d1
print(d1)
d1.clear()
print(d1)

# del d1 # delete d1 dictionary
# print(d1)