from sympy import sympify, factor
from sympy.core.sympify import SympifyError

expr = input("Enter your expression (e.g. x**2 - 9): ")
try:
    parsed = sympify(expr)
except SympifyError:
    print("Invalid Input")
else:
    print(factor(parsed))
