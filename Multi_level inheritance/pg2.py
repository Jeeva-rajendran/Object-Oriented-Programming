from pg1 import A
class B(A):
    b=20
    def __init__(self,p, q):
        A.__init__(self,p)
        self.q = q
    def meth_B(self):
        print(f"I am Method from class B and Instance variable is {self.q}")

