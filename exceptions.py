__author__ = "Nadav"

""" A module for exceptions. """

class CalcException(Exception):
    """ A class for representing a calc error. """

class InvalidExpressionError(CalcException):
    """ A class for representing an invalid expression error. """

    def __init__(self, message: str = ""):
        self.message = message

    def __str__(self) -> str:
        return f"""Invalid Expression! {self.message}"""


class MissingOperandError(CalcException):
    """ A class for representing a missing operand error. """

    def __init__(self, operator: str = ""):
        self.operator = operator

    def __str__(self) -> str:
        return f"""There's a missing Operand! {f"""near {self.operator} """ if self.operator != '' else ''}!"""


class MissingOperatorError(CalcException):
    """ A class for representing a missing operator error. """

    def __init__(self, operand: str = ""):
        self.operand = operand

    def __str__(self) -> str:
        return f"""An operator Expected near {self.operand}"""


class FactorialOfNegativeValue(CalcException):
    """ A class for representing factorial a negative value error. """

    def __init__(self, value: int | float):
        self.value = value

    def __str__(self) -> str:
        return f"""Cannot Factorial a negative value {self.value}!"""


class FactorialOfFloatValue(CalcException):
    """ A class for representing factorial a float value error. """

    def __init__(self, value: float):
        self.value = value

    def __str__(self) -> str:
        return f"""Cannot Factorial a float value {self.value}!"""


class TildeAfterTidleException(CalcException):
    """ A class for representing a tilde after tilde error. """

    def __init__(self):
        ...

    def __str__(self) -> str:
        return f"""Cannot Tilde After a Tilde!"""


class TildeAfterUnaryMinusException(CalcException):
    """ A class for representing a tilde after unary minus error. """

    def __init__(self):
        ...

    def __str__(self) -> str:
        return f"""Cannot Tilde After a Unary Minus!"""


class ParenthesesError(CalcException):
    """ A class for representing a parentheses' error. """

    def __init__(self, message: str = ""):
        self.message = message

    def __str__(self) -> str:
        return f"""An expression with parentheses must contain BOTH right and left parentheses! {self.message}"""


class SumDigitsOfANegativeNumber(CalcException):
    """ A class for representing a sum digits of a negative value error. """

    def __init__(self):
        ...

    def __str__(self) -> str:
        return f"""Cannot Sum the digits of a negative number!"""


class NotANumberException(CalcException):
    """ A class for representing a value cannot be numberize error. """

    def __init__(self, number: str = ""):
        self.number = number

    def __str__(self) -> str:
        return f"""Cannot numberize: \"{self.number}\""""


class NotARealNumberException(CalcException):
    """ A class for representing a value which is complex error. """

    def __init__(self):
        ...

    def __str__(self) -> str:
        return f"""result is not a real Number!"""


class DivisionByZeroException(CalcException):
    """ A class for representing a division by 0 error. """

    def __init__(self):
        ...

    def __str__(self) -> str:
        return f"""Cannot Divide by zero!"""


class ModuloByZeroException(CalcException):
    """ A class for representing a modulo by zero error. """

    def __init__(self):
        ...

    def __str__(self) -> str:
        return f"""Cannot Modulo by zero!"""


class ResultExceedsLimit(CalcException):
    """ A class for representing a result too big error. """

    def __init__(self):
        ...

    def __str__(self) -> str:
        return f"""Result is too big!"""

class ZeroToANegativePowerError(CalcException):
    """ A class for representing a result too big error. """

    def __init__(self):
        ...

    def __str__(self) -> str:
        return f"""Result is too big!"""
