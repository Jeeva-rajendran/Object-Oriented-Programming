class example:
    a=100
    def __init__(self,p):
        self.p=p
    def meth(self):
        print("I am meth")

obj=example(50)
print(obj.a)  #accessing class variable using obj name

print(obj.p)  #accessing instance variable using obj name

obj.meth()  #accessing instance method using obj name

print(example.a)  #accessing class variable using class name
# print(example.p)  AttributeError: type object 'example' has no attribute 'p'
# example.meth()     TypeError: example.meth() missing 1 required positional argument: 'self'

example.meth(obj)    #accessing instance method using class name we have to pass self.
