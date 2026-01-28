from Pexam1 import father
from Pexam2 import mother

class child(father,mother):
    def __init__(self, a,b,c):
        father.__init__(self,a)
        mother.__init__(self,b)
        self.c=c
    def c_meth(self):
        self.f_meth()
        self.m_meth()
        print(f"Method from child class instance variable is {self.c}")

c_obj = child("Father","Mother","child")
c_obj.c_meth()