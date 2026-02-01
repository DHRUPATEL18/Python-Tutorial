# It's like Switch case in C

x = int(input("Enter Number in 1 to 3 : "))

match x:
    case 1:
        print("Num is 1")
    case 2:
        print("Num is 2")
    case 3:
        print("Num is 3")
    case _ if x != 0:
        print("Num is not 0")
    case _ if x == 0:
        print("Num is 0")
    case _: # _ is a default case
        print("Num is not in 1 to 3") # it will only be matched if above case were not matched, so ti basically just an else :

# You can also use if Statement in Case, The execute order is top to down
