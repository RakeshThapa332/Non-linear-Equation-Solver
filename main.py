import numpy as np
import matplotlib.pyplot as plt
from sympy import symbols, sympify, lambdify, diff

def print_instructions():
    print("\n=== Nonlinear Equation Solver ===")
    print("Enter your equation in variable x. Examples:")
    print("  log(x) + exp(x) - 12")
    print("  x*log(x) - 1")
    print("  exp(x) - 5*x")
    print("  x**3 - 2*x - 5")
    print("Rules:")
    print(" - Use '*' for multiplication (e.g., x*log(x), not x log(x))")
    print(" - Use 'log(x)' for natural logarithm (not ln(x))")
    print(" - Use 'exp(x)' for exponential (e.g., exp(x) for e^x)")
    print(" - All other math functions: sin(x), cos(x), tan(x), sqrt(x), etc.")
    print("===========================================")

def get_function():
    x = symbols('x')
    eq_str = input("\nEnter the equation in variable x: ")
    try:
        expr = sympify(eq_str)
    except Exception as e:
        print(f"Invalid expression: {e}")
        print("Tip: Ensure all multiplications use '*', e.g., write 3*x*exp(x) not 3x*exp(x)")
        exit()
    func = lambdify(x, expr, modules=['numpy'])
    try:
        deriv = lambdify(x, diff(expr, x), modules=['numpy'])
    except:
        deriv = None
    return func, deriv, expr, eq_str

def bisection(f, a, b, tol=1e-7, max_iter=100):
    if f(a) * f(b) >= 0:
        print("f(a) and f(b) must have opposite signs.")
        return None, []
    steps = []
    for i in range(max_iter):
        c = (a + b) / 2
        steps.append((i+1, a, b, c, f(c)))
        if abs(f(c)) < tol or abs(b - a) < tol:
            print(f"Root found: {c:.6f} after {i+1} iterations.")
            return c, steps
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
    print("Root not found within iteration limit.")
    return None, steps

def regula_falsi(f, a, b, tol=1e-7, max_iter=100):
    if f(a) * f(b) >= 0:
        print("f(a) and f(b) must have opposite signs.")
        return None, []
    steps = []
    for i in range(max_iter):
        denom = f(b) - f(a)
        if denom == 0:
            print("Zero denominator encountered in Regula Falsi.")
            return None, steps
        c = b - (f(b) * (b - a)) / denom
        steps.append((i+1, a, b, c, f(c)))
        if abs(f(c)) < tol:
            print(f"Root found: {c:.6f} after {i+1} iterations.")
            return c, steps
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
    print("Root not found within iteration limit.")
    return None, steps

def secant(f, x0, x1, tol=1e-7, max_iter=100):
    steps = []
    for i in range(max_iter):
        denom = f(x1) - f(x0)
        if denom == 0:
            print("Denominator zero in Secant method.")
            return None, steps
        x2 = x1 - f(x1) * (x1 - x0) / denom
        steps.append((i+1, x0, x1, x2, f(x2)))
        if abs(f(x2)) < tol:
            print(f"Root found: {x2:.6f} after {i+1} iterations.")
            return x2, steps
        x0, x1 = x1, x2
    print("Root not found within iteration limit.")
    return None, steps

def newton_raphson(f, f_prime, x0, tol=1e-7, max_iter=100):
    steps = []
    for i in range(max_iter):
        fp = f_prime(x0)
        if fp == 0:
            print("Derivative zero encountered.")
            return None, steps
        x1 = x0 - f(x0) / fp
        steps.append((i+1, x0, x1, f(x1)))
        if abs(x1 - x0) < tol:
            print(f"Root found: {x1:.6f} after {i+1} iterations.")
            return x1, steps
        x0 = x1
    print("Root not found within iteration limit.")
    return None, steps

def print_table(steps, headers):
    print("\n" + "\t".join(headers))
    for row in steps:
        print("\t".join([f"{x:.6f}" if isinstance(x, float) else str(x) for x in row]))

def plot_iterations(expr, eq_str, steps, method, interval=None):
    x = symbols('x')
    # Determine x range
    if interval:
        x_vals = np.linspace(interval[0], interval[1], 800)
    else:
        iters = [row[3] for row in steps]
        minx = min(iters) - 1
        maxx = max(iters) + 1
        x_vals = np.linspace(minx, maxx, 800)
    f_plot = lambdify(x, expr, modules=['numpy'])
    y_vals = f_plot(x_vals)
    plt.figure(figsize=(12,7))
    plt.plot(x_vals, y_vals, label=f"$f(x) = {eq_str}$", linewidth=2, color='royalblue')
    plt.axhline(0, color='gray', linestyle='--', linewidth=1)
    plt.xlabel("x", fontsize=13)
    plt.ylabel("f(x)", fontsize=13)
    plt.title(f"{method} Iterations on $f(x)$", fontsize=15)
    plt.grid(True, which='both', linestyle=':', linewidth=0.7, alpha=0.7)

    # Scatter plot for iterations
    xs = [row[3] for row in steps]
    ys = [f_plot(v) for v in xs]
    plt.scatter(xs, ys, color='crimson', marker='o', s=70, zorder=5, label=f"{method} Iterations")
    for i, (xn, yn) in enumerate(zip(xs, ys)):
        plt.annotate(f"{i+1}", (xn, yn), textcoords="offset points", xytext=(0,10), ha='center', fontsize=9, color='black')

    # Highlight the root if found
    if xs:
        plt.scatter(xs[-1], ys[-1], color='limegreen', s=150, edgecolor='black', zorder=6, label="Final Approximation", marker='*')

    plt.legend(fontsize=12, loc='best')
    plt.tight_layout()
    plt.show()

def main():
    print_instructions()
    f, f_prime, expr, eq_str = get_function()
    print("\nChoose the method:")
    print("1. Bisection")
    print("2. Regula Falsi (False Position)")
    print("3. Secant")
    print("4. Newton-Raphson")
    try:
        method = int(input("Enter method number: "))
    except Exception:
        print("Invalid method.")
        return
    if method == 1:
        try:
            a = float(input("Enter lower bound a: "))
            b = float(input("Enter upper bound b: "))
        except Exception:
            print("Invalid input for bounds.")
            return
        root, steps = bisection(f, a, b)
        if steps:
            print_table(steps, ["Iter", "a", "b", "c", "f(c)"])
            plot_iterations(expr, eq_str, steps, "Bisection", interval=(a, b))
    elif method == 2:
        try:
            a = float(input("Enter lower bound a: "))
            b = float(input("Enter upper bound b: "))
        except Exception:
            print("Invalid input for bounds.")
            return
        root, steps = regula_falsi(f, a, b)
        if steps:
            print_table(steps, ["Iter", "a", "b", "c", "f(c)"])
            plot_iterations(expr, eq_str, steps, "Regula Falsi", interval=(a, b))
    elif method == 3:
        try:
            x0 = float(input("Enter first guess: "))
            x1 = float(input("Enter second guess: "))
        except Exception:
            print("Invalid input for guesses.")
            return
        root, steps = secant(f, x0, x1)
        if steps:
            print_table(steps, ["Iter", "x0", "x1", "x2", "f(x2)"])
            plot_iterations(expr, eq_str, steps, "Secant")
    elif method == 4:
        if f_prime is None:
            print("Could not compute derivative automatically. Try another method.")
            return
        try:
            x0 = float(input("Enter initial guess: "))
        except Exception:
            print("Invalid input for initial guess.")
            return
        root, steps = newton_raphson(f, f_prime, x0)
        if steps:
            print_table(steps, ["Iter", "x0", "x1", "f(x1)"])
            plot_iterations(expr, eq_str, steps, "Newton-Raphson")
    else:
        print("Invalid method.")

if __name__ == "__main__":
    main()