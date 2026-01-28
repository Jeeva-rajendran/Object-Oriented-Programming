class mother:
    mot = 200
    def __init__(self,b):
        self.b=b
    def m_meth(self):
        print(f"Method from class mother instance variable is {self.b}")
        print(f"Class variable is {self.mot}")