# python allows the else keyword to be used with for loop and while loop. the program exists loop after the else block  is executed.

for i in range(4):
    print(i)
else: # after complet execution of loop then it is executed and else block is part of foor loop here.
    print("sorry no i")

print("Out of loop")

for i in range(5):
    print(i)
    if i == 1:
        break
else: # it is not executed bcz loop is not complet executed but it was break by id statement so else will be executing
    print("sorry no i")

print("Out of loop")

# this are all thing applied while loop as well !!