"""
same ==  same -> draw 0 point
snake , water --> snake win
snake , gun --> gun win
water , gun --> water win
"""
import random

print("Welcome to DP18 Game >>")
print("Game is : Snake, Water & Gun")

ans = ["Snake", "Water", "Gun"]

user_win = 0
com_win = 0
i = 1

while True:
    print(f"Round {i}")
    i += 1
    point_win = 0
    User_ans = input("Enter your choice : ")
    print("Waiting for computer turns..!")

    com_ans = random.choice(ans)
    print("User Choice :", User_ans, "V/s", "Computer Choice :", com_ans)

    if User_ans == com_ans:
        print("Match is Draw !!")
    elif User_ans == "Snake":
        if com_ans == "Water":
            print("User Win")
            user_win += 1
        elif com_ans == "Gun":
            print("Computer Win")
            com_win += 1
    elif User_ans == "Water":
        if com_ans == "Gun":
            print("User Win")
            user_win += 1
        elif com_ans == "Snake":
            print("Computer Win")
            com_win += 1
    elif User_ans == "Gun":
        if com_ans == "Snake":
            print("User Win")
            user_win += 1
        elif com_ans == "Water":
            print("Computer Win")
            com_win += 1
    else:
        print("Wrong choice !!")

    print("===========================================")

    if com_win == 3:
        print(com_win)
        break
    elif user_win == 3:
        print(user_win)
        break

print("Thank you for Playing !!")






