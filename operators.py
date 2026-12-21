__author__ = "Nadav"

from typing import override
from abstract_classes import *
from calc_config import *
from exceptions import *


class Operand(ExpressionElement):
    """
    A class for representing an Operand (Number).
    An Operand is an ExpressionElement.
    """

    def __init__(self, number: str):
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

        except BaseException:
            raise NotANumberException(number)

    def set_as_int(self, number):
        """ Sets the value of the number. (int) .
            :raises ValueError: If the number is not an integer."""
        if int(number) == float(number):
            self.number = int(number)
            self.type = int
        else:
            raise ValueError

    def set_as_float(self, number):
        """ Sets the value of the number. (float) .
            :raises ValueError: If the number is not a float."""
        if str(number)[-1] == '.' or str(number)[
                0] == '.':  # float number must not start or end with a dot.
            raise ValueError
        self.number = float(number)
        self.type = float

    @override
    def evaluate(self):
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

    symbol = ADD_SYMBOL
    priority = ADD_PRIORITY

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression_1.evaluate() + self.expression_2.evaluate()


class Subtract(BinaryOperator):
    """ A Subtract operator (-).
        It's a binary operator with two operands.
        For Example: Subtract(3,5) represents 3-5."""

    symbol = SUBTRACT_SYMBOL
    priority = SUBTRACT_PRIORITY

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression_1.evaluate() - self.expression_2.evaluate()


class Multiply(BinaryOperator):
    """ A Multiply operator.
        It's a binary operator with two operands.
        For Example: Multiply(3,5) represents 3*5."""

    symbol = MULTIPLY_SYMBOL
    priority = MULTIPLY_PRIORITY

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression_1.evaluate() * self.expression_2.evaluate()


class Divide(BinaryOperator):
    """ A Divide operator.
        It's a binary operator with two operands.
        For Example: Divide(3,5) represents 3/5."""

    symbol = DIVIDE_SYMBOL
    priority = DIVIDE_PRIORITY

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator
        :raise: ZeroDivisionError if the second element equals to 0."""

        if self.expression_2.evaluate() == 0:
            raise DivisionByZeroException
        return self.expression_1.evaluate() / self.expression_2.evaluate()


class Parentheses(UnaryOperator):
    """ A class Parentheses ( ) .
        For Example: Parentheses(3) represents (3)"""

    symbol = LEFT_PARENTHESIS_SYMBOL + RIGHT_PARENTHESIS_SYMBOL
    priority = PARENTHESIS_PRIORITY

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression.evaluate()

    @override
    def __repr__(self):
        """ A string representation. """
        return f"( {self.expression.evaluate()} )"


class Factorial(RightUnaryOperator):
    """ A Factorial operator.
        It's an unary operator with one operand.
        For Example: Factorial(3) represents 3!"""

    symbol = FACTORIAL_SYMBOL
    priority = FACTORIAL_PRIORITY

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.factorial_evaluate()

    @override
    def add_expression(self, expression: ExpressionElement):
        """ Adds an expression to the operator. """
        if not self.has_all_elements():
            self.set_expression(expression)
            self.check_if_result_will_exceed_limit()

    def check_if_result_will_exceed_limit(self):
        """ Checks if the factorial the first expression will exceed the limit.
         :raise ResultExceedsLimit: If the factorial the first expression will exceed the limit."""
        if self.evaluate() > MAX_VALUE_TO_RESULT:
            raise ResultExceedsLimit

    def factorial_evaluate(self) -> int:
        """ Returns the evaluation of this operator """
        value = None
        try:
            value = int(self.expression.evaluate())
            if value != float(self.expression.evaluate()
                              ):  # value in not an int
                raise ValueError
        except ValueError:
            raise FactorialOfFloatValue(self.expression.evaluate())

        total = 1
        if value == 0 or value == 1:
            return 1

        if value < 0:
            raise FactorialOfNegativeValue(self.expression.evaluate())

        for i in range(1, value + 1):
            total *= i

        return total


class Tilde(LeftUnaryOperator):
    """ A Tilda operator.
        It's an unary operator with one operand.
        For Example: Tilda(3) represents ~3"""

    symbol = TILDE_SYMBOL
    priority = TILDE_PRIORITY

    @override
    def set_expression(self, expression: ExpressionElement):
        if isinstance(expression, Tilde):
            raise TildeAfterTidleException
        super().set_expression(expression)

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression.evaluate() * (-1)


class Modulo(BinaryOperator):
    """ A Modulo operator
    It's a binary operator with two operands.
    For Example: Modulo(3,5) represents 3%5."""

    symbol = MODULO_SYMBOL
    priority = MODULO_PRIORITY

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator.
        :raise: ZeroDivisionError if the second element equals to 0."""

        if self.expression_2.evaluate() == 0:
            raise ModuloByZeroException

        return self.expression_1.evaluate() % self.expression_2.evaluate()


class Power(BinaryOperator):
    """ A Power operator.
        It's a binary operator with two operands.
       For Example: Power(3,5) represents 3^5."""

    symbol = POWER_SYMBOL
    priority = POWER_PRIORITY

    scanning_is_left_to_right = True

    # In Math, Power is calculated from right to left, but the instructions said otherwise.
    # To change this behavior, scanning_is_left_to_right must be False

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression_1.evaluate() ** self.expression_2.evaluate()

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
                self.check_if_zero_to_the_negative_power()
                self.check_if_complex()
                self.check_if_result_will_exceed_limit()

    def check_if_result_will_exceed_limit(self):
        """ Checks if the first expression powered by the second expression will exceed the limit.
            :raise ResultExceedsLimit: If the factorial the first expression will exceed the limit."""
        if self.evaluate() > MAX_VALUE_TO_RESULT:
            raise ResultExceedsLimit

    def check_if_complex(self):
        """ Checks if the first expression powered by the second expression will be a complex number.
            :raise NotARealNumberException: If the result is a complex number."""
        if isinstance(self.evaluate(), complex):
            raise NotARealNumberException

    def check_if_zero_to_the_negative_power(self):
        """ Checks if the first expression powered by the second expression will be a zero to a negative power.
            :raise ZeroToANegativePowerError: if there will be a zero to a negative power at evaluation time."""
        if self.expression_1.evaluate() == 0 and self.expression_2.evaluate() < 0:
            raise ZeroToANegativePowerError


class Min(BinaryOperator):
    """ A Min operator. It's a binary operator with two operands."""

    symbol = MIN_SYMBOL
    priority = MIN_PRIORITY

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return min(self.expression_1.evaluate(), self.expression_2.evaluate())


class Max(BinaryOperator):
    """ A Max operator. It's a binary operator with two operands."""

    symbol = MAX_SYMBOL
    priority = MAX_PRIORITY

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return max(self.expression_1.evaluate(), self.expression_2.evaluate())


class Average(BinaryOperator):
    """ An Average operator.
               It's a binary operator with two operands."""

    symbol = AVERAGE_SYMBOL
    priority = AVERAGE_PRIORITY

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return (self.expression_1.evaluate() +
                self.expression_2.evaluate()) / 2


class UnaryMinus(LeftUnaryOperator):
    """ A MinusSign operator."""

    symbol = UNARY_MINUS_SYMBOL
    priority = UNARY_MINUS_PRIORITY

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression.evaluate() * (-1)

    @override
    def set_expression(self, expression: ExpressionElement):
        if isinstance(expression, Tilde):
            raise TildeAfterUnaryMinusException
        super().set_expression(expression)

    @override
    def __repr__(self):
        return "Unary MINUS"


class MinusSign(LeftUnaryOperator):
    """ A MinusSign operator."""

    symbol = MINUS_SIGN_SYMBOL
    priority = MINUS_SIGN_PRIORITY

    @override
    def evaluate(self):
        """ Returns the evaluation of this operator """
        return self.expression.evaluate() * (-1)

    @override
    def __repr__(self):
        return "MINUS Sign"


class SumDigits(RightUnaryOperator):
    """ A SumDigits operator."""

    symbol = SUM_DIGITS_SYMBOL
    priority = SUM_DIGITS_PRIORITY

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
    priority = PARENTHESIS_PRIORITY
    symbol = RIGHT_PARENTHESIS_SYMBOL


class LeftParentheses:
    """ A Left Parentheses operator."""
    priority = PARENTHESIS_PRIORITY
    symbol = LEFT_PARENTHESIS_SYMBOL


# A list of all of the operators.
operators = [
    Add,
    Subtract,
    Multiply,
    Divide,
    Factorial,
    Tilde,
    Modulo,
    Power,
    Average,
    Min,
    Max,
    MinusSign,
    UnaryMinus,
    SumDigits,
]

delimiters = [
    RightParentheses,
    LeftParentheses,
]

# creating a dictionary of operators and symbols. {op_class: op_symbol}

operators_symbols = {operator: operator.symbol for operator in operators}
delimiter_symbols = {delimiter: delimiter.symbol for delimiter in delimiters}

# creating a dictionary of priorities {op_priority: list[op_class]}
priorities: dict[int | float, list[type[Operator]]] = {}
for op in operators:
    if op.priority not in priorities:
        priorities[op.priority] = [op]
    else:
        priorities[op.priority].append(op)
