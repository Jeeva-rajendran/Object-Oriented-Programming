class father:
    fat = 100
    def __init__(self,a):
        self.a=a
    def f_meth(self):
        print(f"Method From Father instance variable is {self.a}")
        print(f"Class variable is {self.fat}")

        