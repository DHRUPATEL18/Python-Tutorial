"""
--> writelines() method

The writelines() method in Python writes a sequence of strings to a file.
The sequence can be any iterable object, such as a list or a tuple.
writelines() method does not add newline characters between the strings in the sequence.
"""

d = open('mytxtr2.txt', 'w')
line = ["DHUR\n", "PATEL\n", "DHRU PATEL"] # These are List is Auto Typed in mytxtr2.txt file
d.writelines(line)
d.close()