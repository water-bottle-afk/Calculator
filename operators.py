__author__ = "Nadav"

from typing import override

from abstract_classes import (BinaryOperator, RightUnaryOperator,
                              LeftUnaryOperator, ExpressionElement, UnaryOperator)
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

    def __init__(self):
        super().__init__(SUBTRACT_SYMBOL, SUBTRACT_PRIORITY)

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression_1.evaluate() - self.expression_2.evaluate()


class Multiply(BinaryOperator):
    """ A Multiply operator (*).
        It's a binary operator with two operands.
        For Example: Multiply(3,5) represents 3*5."""

    def __init__(self):
        super().__init__(MULTIPLY_SYMBOL, MULTIPLY_PRIORITY)

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression_1.evaluate() * self.expression_2.evaluate()


class Divide(BinaryOperator):
    """ A Divide operator (/).
        It's a binary operator with two operands.
        For Example: Divide(3,5) represents 3/5."""

    def __init__(self):
        super().__init__(DIVIDE_SYMBOL, DIVIDE_PRIORITY)

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression_1.evaluate() / self.expression_2.evaluate()


class Parentheses(UnaryOperator):
    """ A class Parentheses ( ) .
        For Example: Parentheses(3) represents (3)"""

    def __init__(self):
        super().__init__(RIGHT_PARENTHESIS_SYMBOL + LEFT_PARENTHESIS_SYMBOL, PARENTHESIS_PRIORITY)

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression.evaluate()

    def __str__(self):
        """ A string representation. """
        return f"( {self.expression.evaluate()} )"

    @override
    def __repr__(self):
        """ A string representation. """
        return f"( {self.expression.evaluate()} )"


class Factorial(RightUnaryOperator):
    """ A Factorial operator (!).
        It's an unary operator with one operand.
        For Example: Factorial(3) represents 3!"""

    def __init__(self):
        super().__init__(FACTORIAL_SYMBOL, FACTORIAL_PRIORITY)

    @override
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


class Tilde(LeftUnaryOperator):
    """ A Tilda operator (~).
        It's an unary operator with one operand.
        For Example: Tilda(3) represents ~3"""

    def __init__(self):
        super().__init__(FACTORIAL_SYMBOL, FACTORIAL_PRIORITY)

    @override
    def set_expression(self, expression: ExpressionElement):
        if isinstance(expression, Tilde):
            raise TildeAfterTidleException

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression.evaluate() * (-1)


class Modulo(BinaryOperator):
    """ A Modulo operator (%)
            It's a binary operator with two operands.
            For Example: Modulo(3,5) represents 3%5."""

    def __init__(self):
        super().__init__(MODULO_SYMBOL, MODULO_PRIORITY)

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression_1.evaluate() % self.expression_2.evaluate()


class Power(BinaryOperator):
    """ A Power operator (^).
               It's a binary operator with two operands.
               For Example: Power(3,5) represents 3^5."""

    def __init__(self):
        super().__init__(POWER_SYMBOL, POWER_PRIORITY)

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression_1.evaluate() ** self.expression_2.evaluate()


class Min(BinaryOperator):
    """ A Min operator. It's a binary operator with two operands."""

    def __init__(self):
        super().__init__(MIN_SYMBOL, MIN_PRIORITY)

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return min(self.expression_1.evaluate(), self.expression_2.evaluate())


class Max(BinaryOperator):
    """ A Max operator. It's a binary operator with two operands."""

    def __init__(self):
        super().__init__(MAX_SYMBOL, MAX_PRIORITY)

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return max(self.expression_1.evaluate(), self.expression_2.evaluate())


class Average(BinaryOperator):
    """ An Average operator.
               It's a binary operator with two operands."""

    def __init__(self):
        super().__init__(AVERAGE_SYMBOL, AVERAGE_PRIORITY)

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return (self.expression_1.evaluate() + self.expression_2.evaluate()) / 2


class UnaryMinus(LeftUnaryOperator):
    """ A MinusSign operator."""

    def __init__(self):
        super().__init__(UNARY_MINUS_SYMBOL, UNARY_MINUS_PRIORITY)

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression.evaluate() * (-1)

    def __repr__(self):
        return "MINUS Sign"


class MinusSign(LeftUnaryOperator):
    """ A MinusSign operator."""

    def __init__(self):
        super().__init__(MINUS_SIGN_SYMBOL, MINUS_SIGN_PRIORITY)

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression.evaluate() * (-1)

    def __repr__(self):
        return "MINUS Sign"


class SumDigits(RightUnaryOperator):
    """ A SumDigits operator."""

    def __init__(self):
        super().__init__(SUM_DIGITS_SYMBOL, SUM_DIGITS_PRIORITY)

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.sum_digits(self.expression.evaluate())

    def sum_digits(self, number: int | float) -> int:
        if number < 0:
            raise SumDigitsOfANegativeNumber

        total = 0
        number = float(str(number).replace('.', ''))
        while number > 0:
            total += number % 10
            number = number // 10
        return int(total)


class RightParentheses:
    """ A Right Parentheses operator."""

    def __init__(self):
        ...


class LeftParentheses:
    """ A Left Parentheses operator."""

    def __init__(self):
        ...


operators_symbols = {
    Add: ADD_SYMBOL,
    Subtract: SUBTRACT_SYMBOL,
    Multiply: MULTIPLY_SYMBOL,
    Divide: DIVIDE_SYMBOL,
    Factorial: FACTORIAL_SYMBOL,
    Tilde: TILDE_SYMBOL,
    Modulo: MODULO_SYMBOL,
    Power: POWER_SYMBOL,
    Average: AVERAGE_SYMBOL,
    Min: MIN_SYMBOL,
    Max: MAX_SYMBOL,
    MinusSign: MINUS_SIGN_SYMBOL,
    UnaryMinus: UNARY_MINUS_SYMBOL,
    RightParentheses: RIGHT_PARENTHESIS_SYMBOL,
    LeftParentheses: LEFT_PARENTHESIS_SYMBOL,
    SumDigits: SUM_DIGITS_SYMBOL,
}

priorities = {
    8: [RightParentheses, LeftParentheses],
    7: [MinusSign],
    6: [Factorial, Tilde, SumDigits],
    5: [Average, Min, Max],
    4: [Modulo],
    3: [Power],
    2.5: [UnaryMinus],
    2: [Multiply, Divide],
    1: [Add, Subtract],
}
