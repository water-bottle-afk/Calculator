__author__ = "Nadav"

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
        self.separated = None
        self.exercise = exercise
        self.parsed_exercise = parsed_exercise if parsed_exercise else []

        self.operators_symbols = operators_symbols
        self.priorities = priorities

        self.all_symbols = self.operators_symbols.values()

    def parse_to_expression(self) -> ExpressionElement:
        """ Modifies the parsed expression into one element expression """
        if len(self.parsed_exercise) == 0:
            raise InvalidExpressionError

        if len(self.parsed_exercise) == 1:
            if issubclass(type(self.parsed_exercise[0]), Operator):
                raise InvalidExpressionError
            else:
                return self.parsed_exercise[0]

        while len(self.parsed_exercise) > 1:
            index_of_operator, index_of_right_parentheses = self.find_next_operator()
            if index_of_operator is None:
                raise InvalidExpressionError('No operator found')

            # update list
            self.set_operands_into_operator(index_of_operator, index_of_right_parentheses)

        return self.parsed_exercise[0]  # only one element

    def set_operands_into_operator(self, operator_index: int, index_of_right_parentheses=None):

        """ Replaces the elements in the separated list with the new expression element """
        # for example:
        # 2   Mul   3   Add   1      (the exercise)
        # Mul  3   Add   1           (set 2 as expression_1)
        # Mul Add   1              (set 3 as expression_2)

        if index_of_right_parentheses is not None:  # creating a Parentheses Operator
            parser_in_parentheses = ExpressionParser("",
                                                     self.parsed_exercise
                                                     [operator_index + 1:index_of_right_parentheses])

            new_expression = parser_in_parentheses.parse_to_expression()
            parentheses_operator = Parentheses()
            parentheses_operator.set_expression(new_expression)
            self.put_parentheses_operator(parentheses_operator, operator_index, index_of_right_parentheses)
            return

        operator = self.parsed_exercise[operator_index]
        operator_relative_indexes = operator.relative_expression_indexes

        try:
            while not operator.has_all_elements():
                left_elements_popped = 0  #
                for relative_index in operator_relative_indexes:

                    index_to_pop = operator_index - left_elements_popped + relative_index
                    if index_to_pop < 0: raise InvalidExpressionError
                    popped_element = self.parsed_exercise.pop(index_to_pop)
                    operator.add_expression(popped_element)
                    if relative_index < 0:
                        left_elements_popped += 1
            return
        except IndexError:
            raise InvalidExpressionError
        except AttributeError:
            raise MissingOperandError(operator.operator_symbol)
        except Exception:
            raise Exception

    def put_parentheses_operator(self, parentheses_operator: Parentheses, index_of_left_parentheses: int,
                                 index_of_right_parentheses: int):
        """ Puts the parentheses expression element in the separated list and remove the previous expression """
        self.parsed_exercise[index_of_left_parentheses] = parentheses_operator
        for index_to_remove in range(index_of_left_parentheses + 1, index_of_right_parentheses + 1):
            self.parsed_exercise.pop(index_of_left_parentheses + 1)

    def parse_exercise_to_list(self) -> list:
        """ Returns a list of the exercises separated by symbols
            for example: 3+5*2 will result
            [Operand(3), Add, Operand(5), Multiply, Operand(2)]"""
        self.check_sequence_of_two_tilde()  # checking tilde after tilde
        buffer = ''
        self.separated = []
        symbols = self.all_symbols
        index_in_separated_list = 0
        for index, ch in enumerate(self.exercise):

            if ch not in symbols:
                buffer += ch
            else:
                if buffer != '':
                    self.separated.append(Operand(Number(buffer).evaluate()))
                    index_in_separated_list += 1
                    buffer = ''

                self.separated.append(self.get_operator_class_by_symbol(ch, index_in_separated_list)())
                index_in_separated_list += 1

        if buffer != '':
            self.separated.append(Operand(Number(buffer).evaluate()))

        self.parsed_exercise = self.separated

    def get_operator_class_by_symbol(self, symbol: str, index: int) -> Operator:
        classes = [cls for cls in self.operators_symbols.keys() if
                   self.operators_symbols[cls] == symbol]

        if len(classes) == 0:
            raise InvalidInput

        if len(classes) == 1:
            return classes[0]

        if Subtract in classes or UnaryMinus in classes or MinusSign in classes:
            return self.get_minus_class(index)

        return None

    def get_minus_class(self, index):
        """ Returns the minus class based on the parsed list.
        :param index: the index of the current operator"""

        if index == 0:  # minus in the beginning is an UnaryMinus
            return UnaryMinus

        if type(self.separated[index - 1]) is UnaryMinus:
            return UnaryMinus

        if type(self.separated[index - 1]) is LeftParentheses:
            return UnaryMinus

        if type(self.separated[index - 1]) is Operand:
            return Subtract
        # MinusSign if before there's an Operator
        if (type(self.separated[index - 1]) in [operator_cls for operator_cls
                                                in operators_symbols if
                                                operator_cls not in (RightParentheses, LeftParentheses, UnaryMinus)]):
            return MinusSign

        return Subtract

    def find_next_operator(self):
        """ Returns the index of the highest priority symbol in exercise
            """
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

        if priority == HIGHEST_PRIORITY:  # Parentheses
            return self.find_parentheses_by_order()

        # setting the scanning of the list from rtl ot ltr for each cls
        return self.get_actual_index(operators_classes)

    def get_actual_index(self, operator_classes):
        """ Get the actual index in the exercise of the next operator by priority"""
        for operator_cls in operator_classes:
            is_left_to_right = operator_cls.scanning_is_left_to_right
            if is_left_to_right:
                enumerate_obj = enumerate(self.parsed_exercise)
            else:
                enumerate_obj = enumerate(self.parsed_exercise[::-1])

            for index, element in enumerate_obj:
                for operator in operator_classes:
                    if issubclass(type(element), operator) and not element.has_all_elements():
                        if is_left_to_right:
                            return index, None
                        else:
                            return len(self.parsed_exercise) - 1 - index, None  # starting from the end
        return None, None

    def find_parentheses_by_order(self):
        last_left_parentheses = None
        last_right_parentheses = None
        for index, element in enumerate(self.parsed_exercise):
            if type(element) == LeftParentheses:
                last_left_parentheses = index
                continue

            if type(element) == RightParentheses:
                if last_left_parentheses is not None:
                    last_right_parentheses = index
                    return last_left_parentheses, last_right_parentheses

                else:
                    raise ParenthesesError("LEFT parentheses is missing!")

        if last_left_parentheses is not None:
            raise ParenthesesError("RIGHT parentheses is missing!")

        return None, None

    def check_sequence_of_two_tilde(self):
        """ check whether a sequence of two tilde exists """

        index_of_first_tilde = self.exercise.find(TILDE_SYMBOL)
        after_tilde = True
        if index_of_first_tilde == -1:
            return

        for i in range(index_of_first_tilde + 1, len(self.exercise)):
            if self.exercise[i] == RIGHT_PARENTHESIS_SYMBOL or self.exercise[i] == LEFT_PARENTHESIS_SYMBOL:
                after_tilde = False

            if self.exercise[i] == TILDE_SYMBOL:
                if after_tilde:
                    raise TildeAfterTidleException
                else:
                    after_tilde = True
