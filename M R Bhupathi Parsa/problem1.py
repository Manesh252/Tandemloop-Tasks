class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def operate(self, op):
        if op == "add":
            return self.a + self.b
        elif op == "sub":
            return self.a - self.b
        elif op == "mul":
            return self.a * self.b
        elif op == "div":
            return self.a / self.b

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter operation (add/sub/mul/div): ")
c = Calculator(a, b)
print("Result:", c.operate(op))
