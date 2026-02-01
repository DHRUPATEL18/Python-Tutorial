print("Welcome To KBC GAME !! ")
print("  Rules & Regulations")
print("   Give simple Answer of this Que and Won prize pool accroing to que !! \n   Noted --> Answer must be in capital blocks")
print("   Point System : \n     CORRECT ANS = 10000RS \n     WORNG ANS = 0")

name = input("Enter Participant name : ")
print()

listQue = ['Who is most successful skipper in IND test cricket ?', 'Which is athlete most followed in social platform form india ?', 'Who is know as King of cricket ?', 'Who is God of cricket ?', 'Who is a Don of cricket ?', 'Who is know as Mr.360 ?', 'Which crickter invented helicopter shot ?', 'How many Virat won ICC awards ?','Who is caption of indian football team in right now ?', 'Indian football rank in world list is ?', 'How many six hit by Virat Kholi in Test ?']
listAns = ['VIRAT', 'VIRAT', 'VIRAT', 'SACHIN', 'BRADMAN', 'ABD', 'DHONI', '19', 'SUNIL CHHETRI', '99', '24']

win = 0

for i in range(1, 10):
    print("Que", i, listQue[i])

    ans = input(" ENTER ANS : ")
    if (ans == listAns[i]):
        print("Correct")
        win = win + 10000
    else:
        print("Wrong, batter luck for next time")
        break

print("\nHey", name,"you won", win,"INR Rupess")