class A:
    a=10
    def __init__(self,p):
        self.p = p 
    def meth_A(self):
        print(f"I am Method from class A and Instance variable is {self.p}")