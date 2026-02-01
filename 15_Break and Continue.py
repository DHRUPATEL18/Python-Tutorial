# This statement using inside the loop body

# Break Statement
for i in range(12):
    if i == 10:
        break
    print(" 5 X", i + 1, "=", 5 * (i + 1))

print("Out of The Loop")

# Continue Statement
for i in range(12):
    if i == 10:
        print("Continue Iteration")
        continue
    print(" 5 X", i + 1, "=", 5 * (i + 1))

# Que --> Do while Loop Emulate

# while True:
#     x = int(input("Enter Your Age : "))
#     if(x>=18):
#         print("YOU CAN DRIVE CAR")
#         break
