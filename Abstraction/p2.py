from p1 import calculator

class mycal(calculator):

    def add(self,num1,num2):

        print(f"Sum : {num1 + num2}")

    def multiply(self,num1,num2):

        print(f"Multiplication : {num1 * num2}")

    def subtraction(self,num1,num2):

        print(f"Subtraction : {num1 - num2}")

    def division(self,num1,num2):
        print(f"Division : {num1 / num2}")
