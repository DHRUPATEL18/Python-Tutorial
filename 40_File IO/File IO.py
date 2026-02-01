"""
Modes in file

--> read (r): This mode opens the file for reading only and gives an error if the file does not exist.
          This is the default mode if no mode is passed as a parameter.

--> write (w): This mode opens the file for writing only and creates a new file if the file does not exist.

--> append (a): This mode opens the file for appending only and creates a new file if the file does not exist.

--> create (x): This mode creates a file and gives an error if the file already exists.

--> text (t): Apart from these modes we also need to specify how the file must be handled.
          t mode is used to handle text files. t refers to the text mode.
          There is no difference between r and rt or w and wt since text mode is the default.
          The default mode is 'r' (open for reading text, synonym of 'rt' ).

--> binary (b): used to handle binary files (images, pdfs, etc.).
"""

# Reading a File
d = open('mytxt.txt', 'r') # it is give info of file, and it is a default mode
print(d)
text = d.read()
print(text)
d.close()

# Writing a File
# p = open('mytxt2.txt', 'w')
# p.write('Hello, DP Is Here!')
# p.close()

with open('mytxt2.txt', 'a') as p: # if you use append mode than whenever you run program
    p.write("DHRUP18")                # Then it will be added in .txt file


