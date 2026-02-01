'''
 --> Exception handling is the process of responding to unwanted or unexpected event in program when a computer runs the code.
 it is deals with avoid these events to the program or system crashing

 --> When these exceptions occur, the Python interpreter stops the current process and passes it to the calling process until it is handled.
 If not handled, the program will crash.
'''


a = input("Enter number : ")
print(f"The multiplication table of {a} is here,")

try:
    for i in range(1, 11): # if we give any number it will succesfully run otherwise it will be throw an error so here we can use try except
        print(f"{int(a)} x {i} = {int(a*i)}")
except :
    print(f"Unvalid Input !!")

print("Some improtent lines of code")
print("End the Program")

# Specific error handling

try :
    num = int(input("Enter Index : "))
    a = [1, 19, 'DHRU', 70, 73]
    print(a[num])
except ValueError: 
    print("Value Error")
except IndexError:
    print("Index Error")
