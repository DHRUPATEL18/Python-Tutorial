"""
--> Importing in Python is the process of loading code from a Python module into the current script.
 This allows you to use the functions and variables defined in the module in your current script
"""

# It is not recommended because all functions and variables defined in the module in your current script
# import math
# a = math.sqrt(18)
# print(a, type(a))

# You can also import specific functions or variables from a module using the from keyword.

# from math import sqrt
# print(sqrt(18))

from math import sqrt, pi

print(sqrt(18))
print(pi)

# importing everything
from math import *

result = sqrt(9)
print(result)  # Output: 3.0

print(pi)  # Output: 3.141592653589793

# as keyword
# import math as m
#
# result = m.sqrt(9)
# print(result)  # Output: 3.0
#
# print(m.pi)  # Output: 3.141592653589793

import math
print(dir(math))  # it displays all functions in module
