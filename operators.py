__author__ = "Nadav"

from typing import override

from abstract_classes import BinaryOperator, UnaryOperator, ExpressionElement
from calc_config import *
from exceptions import *


class Operand(ExpressionElement):
    """
    A class for representing an Operand (Number).
    A number is an ExpressionElement.
    """

    def __init__(self, number: str):
        # A number could be int, float, etc.
        self.number = Operand.parse_from_str_to_number(number)

    @staticmethod
    def parse_from_str_to_number(buffer: str) -> int | float | None:
        try:
            return int(buffer)
        except ValueError:
            pass

        try:
            return float(buffer)
        except ValueError:
            print(f"Value error! The Exercise must contain numbers and symbols only!"
                  f" tried to numberize {buffer}", file=calc_stderr)
            exit(1)  # TODO: add error/Exception/exit values

    def evaluate(self) -> int | float:
        """ :returns the value of the number. """
        return self.number

    def __str__(self) -> str:
        """ A string representation. """
        return str(self.number)

    def __repr__(self) -> str:
        """ A string representation. """
        return str(self.number)


class Add(BinaryOperator):
    """ An Add operator (+).
        It's a binary operator with two operands.
        For Example: Add(3,5) represents 3+5."""

    def __init__(self):
        super().__init__(ADD_SYMBOL, ADD_PRIORITY)

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression_1.evaluate() + self.expression_2.evaluate()


class Subtract(BinaryOperator):
    """ A Subtract operator (-).
        It's a binary operator with two operands.
        For Example: Subtract(3,5) represents 3-5."""

    def __init__(self, expression_1: ExpressionElement, expression_2: ExpressionElement):
        super().__init__(SUBTRACT_SYMBOL, SUBTRACT_PRIORITY)

    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression_1.evaluate() - self.expression_2.evaluate()


class Multiply(BinaryOperator):
    """ A Multiply operator (*).
        It's a binary operator with two operands.
        For Example: Multiply(3,5) represents 3*5."""

    relative_expression_indexes = (-1, 1)

    def __init__(self, expression_1: ExpressionElement, expression_2: ExpressionElement):
        super().__init__(MULTIPLY_SYMBOL, MULTIPLY_PRIORITY, expression_1, expression_2)

    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression_1.evaluate() * self.expression_2.evaluate()


class Divide(BinaryOperator):
    """ A Divide operator (/).
        It's a binary operator with two operands.
        For Example: Divide(3,5) represents 3/5."""

    relative_expression_indexes = (-1, 1)

    def __init__(self, expression_1: ExpressionElement, expression_2: ExpressionElement):
        super().__init__(DIVIDE_SYMBOL, DIVIDE_PRIORITY, expression_1, expression_2)

    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression_1.evaluate() / self.expression_2.evaluate()


class Parentheses:
    """ A class Parentheses ( ) .
        For Example: Parentheses(3) represents (3)"""

    # no relative index.

    def __init__(self, expression: ExpressionElement):
      self.expression = expression

    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression.evaluate()


class Factorial(UnaryOperator):
    """ A Factorial operator (!).
        It's an unary operator with one operand.
        For Example: Factorial(3) represents 3!"""

    relative_expression_indexes = (-1,)

    def __init__(self, expression: ExpressionElement):
        super().__init__(FACTORIAL_SYMBOL, FACTORIAL_PRIORITY, expression)

    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.factorial_evaluate()

    def factorial_evaluate(self) -> int:
        """ Returns the evaluation of this operator """
        try:
            int(self.expression.evaluate())
        except ValueError:
            raise FactorialOfFloatValue(self.expression.evaluate())

        total = 1
        if self.expression.evaluate() == 0 or self.expression.evaluate() == 1:
            return 1

        if self.expression.evaluate() < 0:
            raise FactorialOfNegativeValue(self.expression.evaluate())

        for i in range(1, self.expression.evaluate() + 1):
            total *= i

        return total


class Tilde(UnaryOperator):
    """ A Tilda operator (~).
        It's an unary operator with one operand.
        For Example: Tilda(3) represents ~3"""

    relative_expression_indexes = (1,)

    def __init__(self, expression: ExpressionElement):
        if isinstance(expression, Tilde):
            raise TildeAfterTidleException
        super().__init__(FACTORIAL_SYMBOL, FACTORIAL_PRIORITY, expression)

    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression.evaluate() * (-1)


class Modulo(BinaryOperator):
    """ A Modulo operator (%)
            It's a binary operator with two operands.
            For Example: Modulo(3,5) represents 3%5."""

    relative_expression_indexes = (-1, 1)

    def __init__(self, expression_1: ExpressionElement, expression_2: ExpressionElement):
        super().__init__(MODULO_SYMBOL, MODULO_PRIORITY, expression_1, expression_2)

    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression_1.evaluate() % self.expression_2.evaluate()


class Power(BinaryOperator):
    """ A Power operator (^).
               It's a binary operator with two operands.
               For Example: Power(3,5) represents 3^5."""

    relative_expression_indexes = (-1, 1)

    def __init__(self, expression_1: ExpressionElement, expression_2: ExpressionElement):
        super().__init__(POWER_SYMBOL, POWER_PRIORITY, expression_1, expression_2)

    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression_1.evaluate() ** self.expression_2.evaluate()


class Min(BinaryOperator):
    """ A Min operator (&).
               It's a binary operator with two operands.
               For Example: Min(3,5) represents 3&5."""

    relative_expression_indexes = (-1, 1)

    def __init__(self, expression_1: ExpressionElement, expression_2: ExpressionElement):
        super().__init__(MIN_SYMBOL, MIN_PRIORITY, expression_1, expression_2)

    def evaluate(self):
        """ Returns the evaluation of this operator """
        return min(self.expression_1.evaluate(), self.expression_2.evaluate())


class Max(BinaryOperator):
    """ A Max operator ($).
               It's a binary operator with two operands.
               For Example: Max(3,5) represents 3$5."""

    relative_expression_indexes = (-1, 1)

    def __init__(self, expression_1: ExpressionElement, expression_2: ExpressionElement):
        super().__init__(MAX_SYMBOL, MAX_PRIORITY, expression_1, expression_2)

    def evaluate(self):
        """ Returns the evaluation of this operator """
        return max(self.expression_1.evaluate(), self.expression_2.evaluate())


class Average(BinaryOperator):
    """ An Average operator (@).
               It's a binary operator with two operands.
               For Example: Average(3,5) represents 3@5."""

    relative_expression_indexes = (-1, 1)

    def __init__(self, expression_1: ExpressionElement, expression_2: ExpressionElement):
        super().__init__(AVERAGE_SYMBOL, AVERAGE_PRIORITY, expression_1, expression_2)

    def evaluate(self):
        """ Returns the evaluation of this operator """
        return (self.expression_1.evaluate() + self.expression_2.evaluate()) / 2



class Minus(UnaryOperator):
    """ A MinusSign operator (-)."""



class RightParentheses():
    """ A Right Parentheses operator )."""


class LeftParentheses():
    """ A Left Parentheses operator (."""

