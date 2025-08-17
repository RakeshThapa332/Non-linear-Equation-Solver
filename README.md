
# Non-Linear Equation Solver

A simple Python console application to solve nonlinear equations using four classic numerical methods:

- **Bisection Method**
- **Regula Falsi (False Position)**
- **Secant Method**
- **Newton-Raphson Method**

The program also visualizes the iterative process for each method.

## Features

- Enter any equation in variable `x` (e.g., `log(x) + exp(x) - 12`)
- Choose a numerical method and provide initial guesses or interval
- View iteration tables and convergence steps
- See a plot of the function and the method's approximations

## Requirements

- Python 3.7+
- [numpy](https://numpy.org/)
- [matplotlib](https://matplotlib.org/)
- [sympy](https://www.sympy.org/)

Install dependencies with:

```sh
pip install numpy matplotlib sympy
```

## Usage

Run the script:

```sh
python main.py
```

Follow the prompts:

1. **Enter your equation** in variable `x` (e.g., `x**3 - 2*x - 5`)
2. **Select a method** (1-4)
3. **Provide initial guesses or interval** as requested

The program will display a table of iterations and plot the function with the approximations.

## Equation Input Rules

- Use `*` for multiplication (e.g., `x*log(x)`)
- Use `log(x)` for natural logarithm
- Use `exp(x)` for exponential (`e^x`)
- Other functions: `sin(x)`, `cos(x)`, `tan(x)`, `sqrt(x)`, etc.

## Example

```
=== Nonlinear Equation Solver ===
Enter your equation in variable x. Examples:
  log(x) + exp(x) - 12
  x*log(x) - 1
  exp(x) - 5*x
  x**3 - 2*x - 5
Rules:
 - Use '*' for multiplication (e.g., x*log(x), not x log(x))
 - Use 'log(x)' for natural logarithm (not ln(x))
 - Use 'exp(x)' for exponential (e.g., exp(x) for e^x)
 - All other math functions: sin(x), cos(x), tan(x), sqrt(x), etc.
===========================================
Enter the equation in variable x: x**3 - 2*x - 5
Choose the method:
1. Bisection
2. Regula Falsi (False Position)
3. Secant
4. Newton-Raphson
Enter method number: 1
Enter lower bound a: 2
Enter upper bound b: 3
```

## License

MIT License
