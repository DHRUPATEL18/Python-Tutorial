"""
Seek() function allows you to move the current position within a file to a specific point.
The position is specified in bytes, and you can ove either forward or backward from the current position.

tell() function returns the current position within the file, in bytes.
it is used to keeping track of your location for seeking to a specific position.

truncate() function is give size of the file
"""

D = open('txt1.txt', 'r')
D.seek(10) # Move to the 10th byte in the file
print(D.tell())
DP = D.read(7) # read the next 7 bytes
print(DP)

DP = open('txt2.txt', 'w')
DP.write('Hey DP18..')
# Here " DP18.." Is not printed in txt2.txt file because only 3 bytes allocated of this file to using truncate() method
DP.truncate(3)

PD = open('txt2.txt', 'r')
print(PD.read())