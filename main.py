__author__ = "Nadav"
""" A main module. """

from calculator import Calculator


if __name__ == "__main__":
    while True:

        st = input("Enter expression: ")
        calculator = Calculator(st)
        print(f"{calculator.exercise} = {calculator.calculate()}")


