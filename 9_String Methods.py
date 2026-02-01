# String Are Immutable,  if you are change String Using Methods So it is make new string

a = "Hey i am dhru patel"
print("len fun : ", len(a))
print("Upper fun : ", a.upper())
print("Lower fun : ", a.lower())
print("Replace fun : ", a.replace("dhru", "DP"))
print("Split fun : ", a.split(" "))
print("Count fun : ", a.count("e"))  # How many times 'e' in the string
print("Startswith fun : ", a.startswith("H"))
print("Endswith fun : ", a.endswith("el"))
print("Find fun : ", a.find("a"))  # it is give index, and first occurrence will be accepted
print("Index fun : ", a.index("a"))
print("Swapcase fun : ", a.swapcase())

a1 = "dhru patel"
print("Capitalize fun : ", a1.capitalize())
print("Center fun : ", a1.center(18))
print("Normal Len of String : ", len(a1))
print("Len of String by Using Center fun : ", len(a1.center(18)))

a2 = "??DP??????"
print(a2)
print(a2.rstrip("?"))
# it cannot be strip left side trailing characters.

a3 = "DP18"
print("isnum fun : ", a3.isalnum())  # A-Z, a-z, 0-1
print("isalpha fun : ", a3.isalpha())  # A-Z, a-z
print("isupper fun : ", a3.isupper())
print("islower fun : ", a3.islower())
print("isprintable fun : ", a3.isprintable())
print("isspace fun : ", a3.isspace())  # if Sting has white space then it will give ture otherwise false
print("istitle fun : ", a3.istitle())
print("Title fun : ", a3.title())

a4 = "Dp18"
print(a4, "istitle fun : ", a4.istitle())
