'''
 python docstrings are the strings literals that appears right after the definition of the function, method, class, or module.
'''

def sum (n, m):
    '''it is take a two number, and evaluate '+' operation in between them ''' # it is not comment but it is a docstring
    return n + m
print(sum.__doc__)
print(sum(1,3))
