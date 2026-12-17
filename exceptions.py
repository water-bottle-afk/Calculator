__author__ = "Nadav"

""" A module for exceptions. """


class InvalidExpressionError(Exception):
    def __init__(self, message: str = ""):
        self.message = message

    def __str__(self) -> str:
        return f"""Invalid Expression! {self.message}"""


class InvalidInput(Exception):
    def __init__(self, message: str = ""):
        self.message = message

    def __str__(self) -> str:
        return f"""Invalid Input - unrecognized expression! {self.message}"""


class MissingOperandError(Exception):
    def __init__(self, operator: str = ""):
        self.operator = operator

    def __str__(self) -> str:
        return f"""An operand Expected near {self.operator}!"""

class MissingOperatorError(Exception):
    def __init__(self, operand: str = ""):
        self.operand = operand

    def __str__(self) -> str:
        return f"""An operator Expected near {self.operand}!"""


class FactorialOfNegativeValue(Exception):
    def __init__(self, value: int | float):
        self.value = value

    def __str__(self) -> str:
        return f"""Cannot Factorial a negative value {self.value}!"""


class FactorialOfFloatValue(Exception):
    def __init__(self, value: float):
        self.value = value

    def __str__(self) -> str:
        return f"""Cannot Factorial a float value {self.value}!"""

class TildeAfterTidleException(Exception):
    def __init__(self):
        ...

    def __str__(self) -> str:
        return f"""Cannot Tilde After a Tilde!"""

class TildeAfterUnaryMinusException(Exception):
    def __init__(self):
        ...

    def __str__(self) -> str:
        return f"""Cannot Tilde After a Unary Minus!"""

class ParenthesesError(Exception):
    def __init__(self, message: str = ""):
        self.message = message

    def __str__(self) -> str:
        return f"""An expression with parentheses must contain BOTH right and left parentheses! {self.message}"""

class SumDigitsOfANegativeNumber(Exception):
    def __init__(self):
        ...

    def __str__(self) -> str:
        return f"""Cannot Sum the digits of a negative number!"""


class NotANumberException(Exception):
    def __init__(self, number: str = ""):
        self.number = number

    def __str__(self) -> str:
        return f"""Cannot numberize {self.number}!"""

