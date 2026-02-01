# recursion is a process of defining something in terms itself.

def factorial(n):
    if (n==0 or n ==1):
        return 1
    else:
        return n * factorial(n-1)

print("Factorial :", factorial(4))

def fibonaccci(n):
    if n<=1:
        return n
    else:
        return (fibonaccci(n-1) + fibonaccci(n-2))

print("Fibonacci :", fibonaccci(8))
