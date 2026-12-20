__author__ = "Nadav"

""" A module for exceptions. """


class InvalidExpressionError(Exception):
    """ A class for representing an invalid expression error. """
    def __init__(self, message: str = ""):
        self.message = message

    def __str__(self) -> str:
        return f"""Invalid Expression! {self.message}"""


class InvalidInput(Exception):
    """ A class for representing an invalid Input error. """

    def __init__(self, message: str = ""):
        self.message = message

    def __str__(self) -> str:
        return f"""Invalid Input - empty expression! {self.message}"""


class MissingOperandError(Exception):
    """ A class for representing a missing operand error. """

    def __init__(self, operator: str = ""):
        self.operator = operator

    def __str__(self) -> str:
        return f"""An operand Expected near {self.operator}!"""

class MissingOperatorError(Exception):
    """ A class for representing a missing operator error. """

    def __init__(self, operand: str = ""):
        self.operand = operand

    def __str__(self) -> str:
        return f"""An operator Expected near {self.operand}!"""


class FactorialOfNegativeValue(Exception):
    """ A class for representing factorial a negative value error. """

    def __init__(self, value: int | float):
        self.value = value

    def __str__(self) -> str:
        return f"""Cannot Factorial a negative value {self.value}!"""


class FactorialOfFloatValue(Exception):
    """ A class for representing factorial a float value error. """

    def __init__(self, value: float):
        self.value = value

    def __str__(self) -> str:
        return f"""Cannot Factorial a float value {self.value}!"""

class TildeAfterTidleException(Exception):
    """ A class for representing a tilde after tilde error. """

    def __init__(self):
        ...

    def __str__(self) -> str:
        return f"""Cannot Tilde After a Tilde!"""

class TildeAfterUnaryMinusException(Exception):
    """ A class for representing a tilde after unary minus error. """

    def __init__(self):
        ...

    def __str__(self) -> str:
        return f"""Cannot Tilde After a Unary Minus!"""

class ParenthesesError(Exception):
    """ A class for representing a parentheses' error. """

    def __init__(self, message: str = ""):
        self.message = message

    def __str__(self) -> str:
        return f"""An expression with parentheses must contain BOTH right and left parentheses! {self.message}"""

class SumDigitsOfANegativeNumber(Exception):
    """ A class for representing a sum digits of a negative value error. """

    def __init__(self):
        ...

    def __str__(self) -> str:
        return f"""Cannot Sum the digits of a negative number!"""


class NotANumberException(Exception):
    """ A class for representing a value cannot be numberize error. """

    def __init__(self, number: str = ""):
        self.number = number

    def __str__(self) -> str:
        return f"""Cannot numberize {self.number}!"""

class NotARealNumberException(Exception):
    """ A class for representing a value which is complex error. """

    def __init__(self, number: str = ""):
        self.number = number

    def __str__(self) -> str:
        return f"""{self.number} is not a real Number!"""


class DivisionByZeroException(ZeroDivisionError):
    """ A class for representing a division by 0 error. """

    def __init__(self):
        ...

    def __str__(self) -> str:
        return f"""Cannot Divide by zero!"""


class ModuloByZeroException(Exception):
    """ A class for representing a modulo by zero error. """

    def __init__(self):
        ...

    def __str__(self) -> str:
        return f"""Cannot Modulo by zero!"""
