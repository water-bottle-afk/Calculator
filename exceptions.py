__author__ = "Nadav"

""" A module for exceptions. """

class InvalidExpressionError(Exception):
    def __init__(self, message: str = ""):
        self.message = message

    def __str__(self) -> str:
        f"""Invalid Expression!"""


class MissingOperandError(Exception):
    def __init__(self, operand: str = ""):
        self.operand = operand

    def __str__(self) -> str:
        f"""An operand Expected near {self.operand}!"""
