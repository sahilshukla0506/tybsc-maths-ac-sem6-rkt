from sympy import Symbol, solve, sympify
from sympy.plotting import plot


def func(p, q):
    x = Symbol("x")
    y = Symbol("y")
    soln = solve((p, q), dict=True)
    if not soln:
        print("No solution found.")
        return
    print("Solution(s):", soln[0])
    expr3 = solve(p, y)
    expr4 = solve(q, y)
    if not expr3 or not expr4:
        print("Could not solve both equations explicitly for y.")
        return
    a = plot(expr3[0], expr4[0], legend=True, show=False)
    a[0].line_color = "b"
    a[1].line_color = "r"
    a.show()


if __name__ == "__main__":
    expr1 = input("Enter first eqn (e.g. x**2 - y**2): ")
    expr2 = input("Enter second eqn (e.g. x + y - 2): ")
    try:
        p = sympify(expr1)
        q = sympify(expr2)
        func(p, q)
    except Exception as e:
        print("Invalid Input:", e)
