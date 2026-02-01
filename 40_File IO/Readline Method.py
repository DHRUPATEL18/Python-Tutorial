"""
--> readlines() method

The readline() method reads a single line from the file.
The readlines() method reads all the lines of the file and returns them as a list of strings.

"""

d = open('mytxtr.txt', 'r')

i = 0
while True:
    i = i + 1
    line = d.readline()
    if not line:
        break
    m1 = float(line.split(",")[0])
    m2 = float(line.split(",")[1])
    m3 = float(line.split(",")[2])

    # Here you put m1*2 than the result is --> 1010, 12.512.5,13,13 bcz it is by default string, you can also typecast
    print(f"Marks : Student {i} Python {m1}")
    print(f"Marks : Student {i} Java {m2}")
    print(f"Marks : Student {i} C/C++ {m3}")

