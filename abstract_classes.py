__author__ = "Nadav"

from typing import override

""" A module for the abstract classes. """

from abc import ABC, abstractmethod
from calc_config import *
from exceptions import NotANumberException


class Number:
    """ A class for representing a number. """

    def __init__(self, number:str):
        self.type = None
        self.number = None
        # potential support for Hex, Binary, etc.

        try:
            self.set_as_int(number)
        except ValueError:
            try:
                self.set_as_float(number)
            except ValueError:
                raise NotANumberException(number)

        except:
            raise NotANumberException(number)

    def set_as_int(self, number):
        if int(number) == float(number):
            self.number = int(number)
            self.type = int
        else: raise ValueError

    def set_as_float(self, number):
        if str(number)[-1] == '.' or str(number)[0] == '.' : # float number must not start or end with a dot.
            raise ValueError
        self.number = float(number)
        self.type = float

    def evaluate(self):
        return self.number


class ExpressionElement(ABC):
    """
    Interface for representing an expression element.
    For example,
    1 is an ExpressionElement, (2+3) is too.
    """

    @abstractmethod
    def evaluate(self) -> int | float:
        """ An Abstract method for evaluating the expression. """
        ...

    @abstractmethod
    def __repr__(self) -> str:
        """ A string representation of the expression. """
        ...


class Operator(ExpressionElement):
    """ An Abstract class for representing an operator. """

    def __init__(self, operator_symbol: str, priority: int | float):
        self.operator_symbol = operator_symbol
        self.priority = priority

    scanning_is_left_to_right = None

    @abstractmethod
    def has_all_elements(self):
        """ checks whether the Operator has all the elements it needs. """
        ...

    @abstractmethod
    def add_expression(self, expression: ExpressionElement):
        """ Adds an expression to the operator. """
        ...


class BinaryOperator(Operator):
    """ A class for representing a binary operator.
        A binary operator has its symbol, and two elements. """

    def __init__(self, operator_symbol, priority: int | float):
        super().__init__(operator_symbol, priority)
        self.expression_1 = None
        self.expression_2 = None

    relative_expression_indexes = BINARY_RELATIVE_EXPRESSION_INDEXES
    scanning_is_left_to_right = True

    def set_first_expression(self, expression_1: ExpressionElement):
        """ Sets the first expression. """
        self.expression_1 = expression_1

    def set_second_expression(self, expression_2: ExpressionElement):
        """ Sets the second expression. """
        self.expression_2 = expression_2

    @override
    def has_all_elements(self):
        return self.expression_1 is not None and self.expression_2 is not None

    @override
    def __repr__(self) -> str:
        """ A string representation. """
        return f"({self.expression_1} {self.operator_symbol} {self.expression_2})"

    @override
    def add_expression(self, expression: ExpressionElement):
        """ Adds an expression to the operator. """
        if not self.has_all_elements():
            if self.expression_1 is None:
                self.expression_1 = expression
            else:
                self.expression_2 = expression


class UnaryOperator(Operator):
    """ A class for representing a unary operator."""

    def __init__(self, operator_symbol: str, priority: int | float):
        super().__init__(operator_symbol, priority)
        self.expression = None

    def set_expression(self, expression: ExpressionElement):
        self.expression = expression

    @override
    def has_all_elements(self):
        return self.expression is not None

    def __repr__(self) -> str:
        """ A string representation. """
        ...

    @override
    def add_expression(self, expression: ExpressionElement):
        """ Adds an expression to the operator. """
        if not self.has_all_elements():
            self.set_expression(expression)


class RightUnaryOperator(UnaryOperator):
    """ A class for representing a right unary operator."""

    def __init__(self, operator_symbol: str, priority: int | float):
        super().__init__(operator_symbol, priority)

    relative_expression_indexes = (-1,)
    scanning_is_left_to_right = True

    @override
    def __repr__(self):
        """ A string representation. """
        return f"({self.expression} {self.operator_symbol})"


class LeftUnaryOperator(UnaryOperator):
    """ A class for representing a left unary operator."""

    def __init__(self, operator_symbol: str, priority: int | float):
        super().__init__(operator_symbol, priority)

    relative_expression_indexes = (1,)
    scanning_is_left_to_right = False

    @override
    def __repr__(self):
        """ A string representation. """
        return f"({self.operator_symbol} {self.expression})"
