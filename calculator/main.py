from pkg.calculator import Calculator
import sys

def main():
    expr = sys.argv[1]
    calc = Calculator()
    result = calc.evaluate(expr)
    print(result)

if __name__ == "__main__":
    main()
