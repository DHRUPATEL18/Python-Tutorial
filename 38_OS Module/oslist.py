import os

d = os.listdir("data")

for i in d:
    print(i)
    print(os.listdir(f"data/{i}"))

print(os.getcwd()) # it shows where you are working in right now
os.chdir("/Users")
print(os.getcwd()) # it is used to change a dic

# you can also make file searching program you can also explorer this module by self
