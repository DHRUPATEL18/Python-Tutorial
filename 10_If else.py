'''
 -> if
 -> if - else
 -> if - else -elif
 -> nested if -else - elif   ---> it is if statement which is declared the other if statements
'''
a = int(input("Enter your Age : "))
print("Your Agr is :", a)

if a > 18:
    print("You can Drive")
else:
    print("You cannot Drive")

# Conditional Operator
print("> =", a >= 18)
print("< =", a <= 18)
print("= =", a == 18)
print("! =", a != 18)

print("--------------------")

num = int(input("Enter Number to check : "))
print("Number is :", num)

if (num < 0):
    print("It is Negative Number")
elif (num == 0):
    print("It is Zero")
elif (num > 0):
    print("It is Positive Number")
else:
    print("Your Enter Number is invalid so -> Enter Your Number Again")
