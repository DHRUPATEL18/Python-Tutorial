# For loop can iterate over a sequence of iterable object [ Strings, Lists, Sets, Tuples, Dictionaries]

# x = "DHRU"
# for i in x:
#     print(i)
#     if i == "D":
#         print("DP18")

# color = ["RED", "BLUE", "GREEN", "YELLOW"]
# for i in color:
#     print(i)
#     for a in i:
#         print(a)

print("First Loop --> range(2)")
for k in range(2): # k index start with 0
    print(k+1)

print("Second Loop  --> range(1, 2)")
for k in range(1, 2): # in range(a, b) --> 'a' is printed and 'b' is not printed but 'b-1' is printed
    print(k)

print("Third Loop --> range(1, 4, 2)")
for k in range(1, 4, 2): # in range(a,b,c) --> 'c' is increment in a next repeat loop
    print(k)