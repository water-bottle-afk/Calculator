__author__ = "Nadav"
""" A main module. """

from calculator import Calculator

if __name__ == "__main__":
    calculator = Calculator("2^2%3")
    print(f"{calculator.exercise} = {calculator.calculate()}")
