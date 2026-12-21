__author__ = "Nadav"

from typing import override

""" A module for the abstract classes. """

from abc import ABC, abstractmethod
from calc_config import *


class ExpressionElement(ABC):
    """
    An Interface for representing an expression element.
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

    symbol: str = ""
    priority: int | float = 0
    scanning_is_left_to_right: bool | None = None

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

    def __init__(self):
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
        return f"({self.expression_1} {self.symbol} {self.expression_2})"

    @override
    def add_expression(self, expression: ExpressionElement):
        """ Adds an expression to the operator.
        if the first expression does NOT exist, it sets it.
        if the first expression exists, the second expression is added. """

        if not self.has_all_elements():
            if self.expression_1 is None:
                self.expression_1 = expression
            else:
                self.expression_2 = expression


class UnaryOperator(Operator):
    """ A class for representing a unary operator."""

    def __init__(self):
        self.expression = None

    def set_expression(self, expression: ExpressionElement):
        """ sets the expression. """
        self.expression = expression

    @override
    def has_all_elements(self):
        return self.expression is not None

    @override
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

    relative_expression_indexes = RIGHT_UNARY_RELATIVE_EXPRESSION_INDEXES
    scanning_is_left_to_right = True

    @override
    def __repr__(self):
        """ A string representation. """
        return f"({self.expression} {self.symbol})"


class LeftUnaryOperator(UnaryOperator):
    """ A class for representing a left unary operator."""

    relative_expression_indexes = LEFT_UNARY_RELATIVE_EXPRESSION_INDEXES
    scanning_is_left_to_right = False

    @override
    def __repr__(self):
        """ A string representation. """
        return f"({self.symbol} {self.expression})"
