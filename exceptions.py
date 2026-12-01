__author__ = "Nadav"

""" A module for exceptions. """


class InvalidExpressionError(Exception):
    def __init__(self, message: str = ""):
        self.message = message

    def __str__(self) -> str:
        return f"""Invalid Expression!"""


class MissingOperandError(Exception):
    def __init__(self, operand: str = ""):
        self.operand = operand

    def __str__(self) -> str:
        return f"""An operand Expected near {self.operand}!"""


class FactorialOfNegativeValue(Exception):
    def __init__(self, value: int | float):
        self.value = value

    def __str__(self) -> str:
        return f"""Cannot Factorial a negative value {self.value}!"""


class FactorialOfFloatValue(Exception):
    def __init__(self, value: float):
        self.value = value

    def __str__(self) -> str:
        f"""Cannot Factorial a float value {self.value}!"""
