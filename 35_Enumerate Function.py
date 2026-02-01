"""
The enumerate function is a built-in function in Python that allows you to loop over a sequence (such as a list, 
tuple, or string) and get the index and value of each element in the sequence at the same time.
"""
l = [1, 27, 73, 70, 99]

# index = 0 # in this cause if we need index than you want like that type of cade
# for i in l:
#     print(i)
#     if index == 3:
#         print("DHRU")
#     index += 1

for index,i in enumerate(l):  # By default index value is starts from 0
    print(i)
    if index == 3:
        print("DP18")

# As you can see, the enumerate function returns a tuple containing the index and value of each element in the sequence.
# You can use the for loop to unpack these tuples and assign them to variables, as shown in the example above.

l2 = ['apple', 'mango', 'charry']

for index, i in enumerate(l2):
    print(f"{index+1}. {i}")

