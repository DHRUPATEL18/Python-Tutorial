'''
The os module in Python is a built-in library that provides functions for interacting with the operating system.
It allows you to perform a wide variety of tasks, such as reading and writing files, interacting with the file system,
and running system commands.
'''

import os

# os.mkdir("data") # create dic in system

# for i in range(0,10):
#     os.mkdir(f"data/Day{i+1} # it will be make dic in data is 1 to 9

# for i in range(0, 10):
#     os.rename(f"data/Day {i+1}", f"data/Tutroial {i+1}") # rename all file

folders = os.listdir("data")

print(folders)

for folder in folders:
    print(folder)
