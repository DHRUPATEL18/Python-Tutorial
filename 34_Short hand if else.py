a = 18
b = 76
print(a) if a > b else print("=") if a == b else print(b)
# left to right

c = 81 if a > b else 0
print(c)

'''
result = value_if_true if condition else value_if_false

if condition:
    result = value_if_true
else:
    result = value_if_false
'''