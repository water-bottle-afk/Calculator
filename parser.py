__author__ = "Nadav"

import sys
from typing import Tuple

from abstract_classes import ExpressionElement, Operator, UnaryOperator
from operators import *
from calc_config import *
from exceptions import *


class ExpressionParser:
    """
    A binary expression parser. A binary expression is an expression
    which can be written with parentheses '()'.
    A class for parsing a string into a binary expression
    For example: '2+3*5' would become Add(2, Multiply(3, 5))
    """

    def __init__(self, exercise: str = "", parsed_exercise=None):
        self.exercise = exercise
        self.parsed_exercise = parsed_exercise if parsed_exercise else []

        self.operators_symbols = {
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
            Minus: MINUS_SYMBOL,
            RightParentheses: RIGHT_PARENTHESIS_SYMBOL,
            LeftParentheses: LEFT_PARENTHESIS_SYMBOL,
        }

        self.priorities = {
            8: [RightParentheses, LeftParentheses],
            7: [Minus],
            6: [Factorial, Tilde],
            5: [Average, Min, Max],
            4: [Modulo],
            3: [Power],
            2: [Multiply, Divide],
            1: [Add, Subtract],
        }

        self.all_symbols = self.operators_symbols.values()

    #  self.parse_exercise_to_list()

    def parse_to_expression(self) -> ExpressionElement:
        """ Modifies the parsed expression into one element expression """

        while len(self.parsed_exercise) > 1:

            index_of_operator, index_of_right_parentheses = self.find_highest_priority_operator()
            if index_of_operator is None:
                raise InvalidExpressionError('No operator found')

            # update list
            self.set_operands_into_operator(index_of_operator, index_of_right_parentheses)

        return self.separated_by_symbols[0]  # only one element

    def handle_parentheses(self):
        right_parentheses_index, left_parentheses_index = self.find_parentheses()
        parser_parentheses = ExpressionParser("".join(
            [str(item) for item in
             self.separated_by_symbols[right_parentheses_index + 1:left_parentheses_index]]))

        parentheses_expression = Parentheses(parser_parentheses.parse_to_expression())

        # replace
        for index in range(right_parentheses_index, left_parentheses_index + 1):
            self.separated_by_symbols.pop(right_parentheses_index)

        self.separated_by_symbols.insert(right_parentheses_index, parentheses_expression)

    def find_parentheses(self):
        """ finds the indexes of parentheses """
        index_of_right_parentheses = 0
        index_of_left_parentheses = 0

        for index, ch in enumerate(self.separated_by_symbols):
            if ch == RIGHT_PARENTHESIS_SYMBOL:
                index_of_right_parentheses = index
            if ch == LEFT_PARENTHESIS_SYMBOL:
                index_of_left_parentheses = index

                return index_of_right_parentheses, index_of_left_parentheses

        return None, None

    def set_operands_into_operator(self, operator_index: int, index_of_right_parentheses=None):

        """ Replaces the elements in the separated list with the new expression element """

        if index_of_right_parentheses is not None:  # creating an Parentheses Operator
            parser_in_parentheses = ExpressionParser("",
                                                     self.parsed_exercise
                                                     [operator_index + 1:index_of_right_parentheses])

            new_expression = parser_in_parentheses.parse_to_expression()
            parentheses_expression = Parentheses(new_expression)
            self.put_parentheses_expression(parentheses_expression, operator_index, index_of_right_parentheses)
            return

        operator_relative_indexes = self.parsed_exercise[operator_index].relative_expression_indexes

        try:
            left_elements_poped = 0  #

            for relative_index in operator_relative_indexes:
                self.parsed_exercise.pop(operator_index - left_elements_poped + relative_index)
                if relative_index < 0:
                    left_elements_poped += 1
        except IndexError:
            raise InvalidExpressionError

        # for example:
        # 0   1   2   3   4      (indexes)
        # 2  Mul  3   +   1      (the exercise)
        # Mul 3   +  1           (del 2)
        # Mul +   1              (del 3)


    def put_parentheses_expression(self, parentheses_expression: Parentheses, index_of_left_parentheses: int,
                                   index_of_right_parentheses: int):
        """ Puts the parentheses expression element in the separated list and remove the previous expression """
        self.parsed_exercise[index_of_left_parentheses] = parentheses_expression
        for index_to_remove in range(index_of_left_parentheses + 1, index_of_right_parentheses+1):
            self.parsed_exercise.pop(index_to_remove)

    def parse_exercise_to_list(self) -> list:
        """ Returns a list of the exercises separated by symbols
            for example: 3+5*2 will result
            [Operand(3), Add, Operand(5), Multiply, Operand(2)]"""

        buffer = ''
        separated = []
        symbols = self.all_symbols

        for index, ch in enumerate(self.exercise):
            if ch not in symbols:
                buffer += ch
            else:
                if buffer != '':
                    separated.append(Operand(buffer))
                    buffer = ''

                separated.append(self.get_operator_class_by_symbol(ch, index))

        if buffer != '':
            separated.append(Operand(buffer))

        return separated

    def get_operator_class_by_symbol(self, symbol: str, index: int) -> Operator:
        classes = [cls for cls in self.operators_symbols.keys() if
                   self.operators_symbols[cls] == symbol]

        if len(classes) == 0:
            raise InvalidInput

        if len(classes) == 1:
            return classes[0]

        if Subtract in classes or Minus in classes:

            if self.exercise[index - 1] in self.operators_symbols.values() and \
                    self.exercise[index - 1] != RIGHT_PARENTHESIS_SYMBOL:
                return Minus

            if index == 0:  # '-' in the beginning is a Minus
                return Minus

            return Subtract

        return None

    def find_highest_priority_operator(self):
        """ Returns the index of the highest priority symbol in exercise """
        priority_values = sorted(list(self.priorities.keys()), reverse=True)

        for priority in priority_values:  # From the highest priority to lowest
            index, index_of_right_parentheses = self.find_operator_by_priority(priority)
            if index is not None:
                return index, index_of_right_parentheses

        return None, None

    def find_operator_by_priority(self, priority: int) -> Tuple[int, int | None]:
        """ Gets a list of operands classes, returns the index in the exercise
         Mathematical Order"""
        operators_classes = self.priorities[priority]

        if priority == HIGHEST_PRIORITY:
            return self.find_parentheses_by_order()

        for index, element in enumerate(self.parsed_exercise):
            for operator in operators_classes:
                if element == operator:
                    return index, None

        return None, None

        # symbols_and_indexes = []
        #
        # for operator in operators_classes:
        #     self.add_all_appearances_of_operator(operator)
        #
        # if not symbols_and_indexes:
        #     return None, None
        #
        # min_index = symbols_and_indexes[0][1]
        #
        # symbol_to_return, index_to_return = symbols_and_indexes[0][0], symbols_and_indexes[0][1]
        # for symbol, index in symbols_and_indexes:
        #     if index < min_index:
        #         min_index = index
        #         index_to_return = index
        #         symbol_to_return = symbol

    def find_parentheses_by_order(self):
        last_left_parentheses = None
        last_right_parentheses = None
        for index, element in enumerate(self.parsed_exercise):
            if element == LeftParentheses:
                last_left_parentheses = index
                continue

            if element == RightParentheses:
                if last_left_parentheses is not None:
                    last_right_parentheses = index
                    return last_left_parentheses, last_right_parentheses

                else:
                    raise ParenthesesError("LEFT parentheses is missing!")

        if last_left_parentheses is not None:
            raise ParenthesesError("RIGHT parentheses is missing!")

        return None, None
