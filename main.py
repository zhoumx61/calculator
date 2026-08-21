'''
class Calculator:

    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

    def validation(self):
        if str(self.num1).isnumeric() and str(self.num2).isnumeric():
            self.num1 = int(self.num1)
            self.num2 = int(self.num2)
            return True
        else:
            return False

    def plus(self):
        if self.validation():
            return self.num1 + self.num2
        return "input error, please enter a number"


    def minus(self):
        if self.validation():
            return self.num1 - self.num2
        return "input error, please enter a number"

    def multiply(self):
        if self.validation():
            return self.num1 * self.num2
        return "input error, please enter a number"

    def divide(self):
        if self.validation():
            return self.num1 / self.num2
        return "input error, please enter a number"

calculator = Calculator('pp',4)
print(calculator.plus())

"""
def calculation(num1, num2, operation):
    num1 = int(num1)
    num2 = int(num2)
    if str(num1).isnumeric() and str(num2).isnumeric():
        if operation == '+':
            return num1 + num2
        if operation == '-':
            return num1 - num2
        if operation == '*':
            return num1 * num2
        if operation == '/':
            return num1 / num2
        return "input error, please enter correct operator"
    else:
        return "input error, please enter a number"

num1 = ('5')
num2 = (2)
operation = ('*')
print(calculation(num1, num2, operation))
"""