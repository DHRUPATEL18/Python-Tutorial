import random
def w(s):
    randomLetter1 = chr(random.randint(ord('a'), ord('z')))
    randomLetter2 = chr(random.randint(ord('a'), ord('z')))
    randomLetter01 = chr(random.randint(ord('a'), ord('z')))
    randomLetter02 = chr(random.randint(ord('a'), ord('z')))

    return randomLetter01 + randomLetter02 + s[1:]+s[0] + randomLetter1 + randomLetter2

a = input("Enter you msg to mr.unkown : ")
b = a.split(" ")

codmsgl = []

for i in b:
    if len(i) == 1:
        randomLetter11 = chr(random.randint(ord('a'), ord('z')))
        randomLetter22 = chr(random.randint(ord('a'), ord('z')))
        i = randomLetter11 + i + randomLetter22
        codmsgl.append(i)
    elif len(i) == 2:
        i = i[::-1]
        codmsgl.append(i)
    else:
        codmsgl.append(w(i))

codmsg = " ".join(codmsgl)
print("Waiting for Converting your msg into code language...!")
print("Your msg :", codmsg)

ans = int(input("You want decode this msg (yes = 1 or no = 2) : "))

orgmsgl = []


for i in codmsgl:
    if len(i) == 2:
        i = i[::-1]
        orgmsgl.append(i)
    elif len(i) == 3:
        i = i[1:2]
        orgmsgl.append(i)
    else:
        i = i[-3] + i[2:-3]
        orgmsgl.append(i)

if ans == 1:
    orgmsg = " ".join(orgmsgl)
    print("mr.unkown your orignal msg :", orgmsg)
elif ans == 2:
    print("Exit..!!")
else:
    pass











