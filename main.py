__author__ = "Nadav"
""" A main module. """

from calculator import Calculator

if __name__ == "__main__":
    calculator = Calculator("11*(3+5)")
    print(f"{calculator.exercise} = {calculator.calculate()}")
