'''
Using of it --> it is generally used for doing the concluding tasks like closing file resources
 or closing database connection or may be ending the program execution with a delightful message.

try:
   #statements which could generate
   #exception
except:
   #solution of generated exception
finally:
    #block of code which is going to
    #execute in any situation
'''

# try:
#     a = int(input("Enter the Index : "))
#     list  = [1, 2, 3, 4, 5, 6, 7, 8, 9]
#     print(list[a])
# except:
#     print("Index Error")
# # finally: # always run but the question is you can run also using simple print() function
# #     print("I'm always executed !")
# print("I'm always executed !") # so here the doubt is why you need finally keyword

def fun(): # function hve rule after return value the function nothing will be executed.
    try:
        list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        a = int(input("Enter the Index : "))
        print(list[a])
        return 0
    except:
        print("Index Error !!")
        return 1

    finally: # so here we have to use finally keyword to execute code after return value
        print("I'm always executed --> in finally keyword")
    print("I'm not executed --> out of finally keyword")

x = fun()
print(x)