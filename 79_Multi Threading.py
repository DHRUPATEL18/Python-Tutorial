"""
Multithreading is a technique in programming that allows multiple threads of execution to run concurrently
within a single process.
In Python, we can use the threading module to implement multithreading.

To create a thread, we need to create a Thread object and then call its start() method.
The start() method runs the thread and then to stop the execution, we use the join() method.
"""

import threading
import time


# Some working is gone
def fun(sec):
    print(f"Sleeping for {sec}")
    time.sleep(sec)


# Normal way
# fun(4)
# fun(2)
# fun(1)

# Using Threading

# tt1 = time.perf_counter()

# t1 = threading.Thread(target=fun, args=[4])
# t3 = threading.Thread(target=fun, args=[2])
# t2 = threading.Thread(target=fun, args=[1])

# t1.start()
# t3.start()
# t2.start()

# tt2 = time.perf_counter()

# print(tt2 - tt1)
# Answer --> Near 0s bcz here Threading was started and all process goes on background


tt1 = time.perf_counter()

t1 = threading.Thread(target=fun, args=[4])
t3 = threading.Thread(target=fun, args=[2])
t2 = threading.Thread(target=fun, args=[1])

t1.start()
t3.start()
t2.start()

t1.join()
t2.join()
t3.join()

tt2 = time.perf_counter()

print(tt2 - tt1)
# Here Answer is Near 4s bcz after starting thread, the all process will go to completion and then program was executed
