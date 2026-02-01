"""
--> It is used for improving the performance of a program by storing the results of a function call so that you can
    reuse the result instead of recomputing them every time the function is called.

--> Function Caching can be archived using the function.lru_cache decorator.
--> Used for memoization
"""

import functools
import time


@functools.lru_cache(maxsize=None)
def fun(n):
    time.sleep(4)
    return 18 * n


print(fun(1))
print("done")
print(fun(2))
print("done")
print(fun(1))
print("done")
print(fun(2))
print("done")
