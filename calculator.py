class Calculator:
    def __init__(self, op1: float, op2: float):
        self.op1 = op1
        self.op2 = op2

    def sum(self):
        return self.op1 + self.op2

    def subtract(self):
        return self.op1 - self.op2

    def multiply(self):
        return self.op1 * self.op2

    def divide(self):
        if self.op2 == 0:
            print("Cannot divide by 0!")
            return None
        return self.op1 / self.op2


calculator = Calculator(8, 7)

print(calculator.sum())
print(calculator.subtract())
print(calculator.multiply())
print(calculator.divide())

calculator1 = Calculator(8, 0)

print(calculator1.sum())
print(calculator1.subtract())
print(calculator1.divide())
print(calculator1.multiply())
