__author__ = "Nadav"
""" A main module. """

from calculator import Calculator
from parser import ExpressionParser

if __name__ == "__main__":
    # calculator = Calculator("()")
    # print(f"{calculator.exercise} = {calculator.calculate()}")

    st = "2--(-3+4)"
    e = ExpressionParser(st)
    e.parse_to_expression()

