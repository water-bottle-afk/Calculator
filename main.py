__author__ = "Nadav"
""" A main module. """

from calculator import Calculator
from parser import ExpressionParser
from operators import Minus

if __name__ == "__main__":
    calculator = Calculator("(2-5--(-3+4))")
    print(f"{calculator.exercise} = {calculator.calculate()}")


