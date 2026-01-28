from pg2 import B

class C(B):
    c=30
    def __init__(self, p, q, r):
        B.__init__(self, p, q)
        self.r = r
    def meth_C(self):
        self.meth_A()
        self.meth_B()
        print(f"I am Method from class C and instance variable is {self.r}")
    def class_variable(self):
        print("*"*50)
        print(f"Class variable of Class A {self.a}")
        print(f"Class variable of Class B {self.b}")
        print(f"Class variable of Class C {self.c}")
       

obj_c = C(100,200,300)
obj_c.meth_C()
obj_c.class_variable()