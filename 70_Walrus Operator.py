# a = True
# print(a := False)
#
# lists = [1, 2, 3, 4, 5]
#
# while (n := len(lists)) > 0:
#     print(lists.pop())

foods = list()

while True:
    food = input("Enter name of item : ")
    foods.append(food)
    if food == "quit":
        break


# Same Thing Using walrus operator

foods1 = list()

while (food1 := input("Enter name of item : ")) != "quit":
    foods1.append(food1)
