# Dictionaries are ordered collection of data items. Store multiple items in a single variable. (key-value pairs)

dic = {
    18 : "virat",
    7 : "dhoni",
    10 : "sachin",
    17 : "ABD"
}
print(dic) # print whole dictionary
print(dic[18]) # print single data item of dictionary

# Accessing all keys
print(dic.keys()) # way 1
for i in dic.keys(): # way 2
    print(i)

# Print All values
print(dic.values())
# for i in dic.values(): # printing all values
#     print(i)

# if key doesnot exists
# print(dic[19]) # it will be give error in program
print(dic.get(19)) # it will give none, if 19 key doesn't exist in dictionary

# But if key exists, --> output of following two line is dhoni
# print(dic[7])
# print(dic.get(7))

# f string use to print key as well as their values
for i in dic.keys():
    print(f"{i} --> {dic[i]} ")

# printing key-value pairs
print(dic.items())
for i, j in dic.items():
    print(f"{i} --> {j}")