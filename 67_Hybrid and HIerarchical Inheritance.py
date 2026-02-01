# Hybrid Inheritance

class a:
    pass

class b(a):
    pass

class c(a):
    pass

class d(b, c):
    pass

# Hierarchical Inheritance

"""      A
         |
  ---------------     
  |      |      |
  B      C      D
 / \    / \    / \ 
 B1B2   C1C2   D1D2
"""

class A:
    pass

class B(A):
    pass

class C(A):
    pass

class D(B):
    pass

class E(B):
    pass

class F(C):
    pass

class G(C):
    pass
