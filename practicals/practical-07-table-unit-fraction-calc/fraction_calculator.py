from fractions import Fraction


def add(a, b):
    print("Result of Addition:", a + b)


def sub(a, b):
    print("Result of Subtraction:", a - b)


def mul(a, b):
    print("Result of Multiplication:", a * b)


def div(a, b):
    if b == 0:
        print("Cannot divide by zero")
    else:
        print("Result of Division:", a / b)


if __name__ == "__main__":
    a = Fraction(input("Enter first fraction (e.g. 2/3): "))
    b = Fraction(input("Enter second fraction (e.g. 4/5): "))

    op = int(input("Operation to perform:\n1. Add\n2. Subtract\n3. Multiply\n4. Divide\n"))
    if op == 1:
        add(a, b)
    elif op == 2:
        sub(a, b)
    elif op == 3:
        mul(a, b)
    elif op == 4:
        div(a, b)
    else:
        print("Invalid input")
