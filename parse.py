__author__ = "Nadav"

from operators import *
from calc_config import *
from exceptions import *


class ExpressionParser:
    """
    An expression parser.
    A class for parsing a string into a binary expression
    For example: '2+3*5' would become Add(2, Multiply(3, 5))
    """

    def __init__(self, exercise: str = ""):
        self.separated = None
        self.exercise = exercise
        self.operators_symbols = operators_symbols
        self.delimiter_symbols = delimiter_symbols
        self.priorities = priorities
        self.all_symbols = set(self.operators_symbols.values()).union(
            set(self.delimiter_symbols.values()))

        self.validate_no_missing_operator()
        self.remove_spaces()

    def validate_no_missing_operator(self):
        """ Validates that there's no missing operator
        :raises MissingOperatorError: if there is a missing operator"""

        exercise = self.exercise.strip().replace("\n", " ").replace("\t", " ")
        seen_operand = False
        seen_space = False
        for ch in exercise:
            if ch == ' ':
                seen_space = True
                continue

            if ch == RIGHT_PARENTHESIS_SYMBOL:
                seen_space = False
                seen_operand = True
                continue

            if ch == LEFT_PARENTHESIS_SYMBOL:
                if seen_operand:
                    raise MissingOperatorError(ch)
                seen_space = False
                seen_operand = False
                continue

            if ch in self.all_symbols:
                seen_space = False
                seen_operand = False
                continue

            if seen_operand and seen_space:
                raise MissingOperatorError(ch)

            seen_operand = True
            seen_space = False

    def remove_spaces(self):
        """ Removes spaces from exercise """

        self.exercise = self.exercise.strip().replace(
            " ",
            "").replace(
            "\n",
            "").replace(
            "\t",
            "")

    def parse_exercise_to_list(self) -> list[ExpressionElement]:
        """ Returns a list of the exercises separated by symbols
            for example: 3+5*2 will result
            [Operand(3), Add, Operand(5), Multiply, Operand(2)]
            :return List of ExerciseElements"""

        buffer = ''
        self.separated = []
        symbols = self.all_symbols
        index_in_separated_list = 0
        for index, ch in enumerate(self.exercise):

            if ch not in symbols:
                buffer += ch
            else:
                if buffer != '':
                    self.separated.append(Operand(buffer))
                    index_in_separated_list += 1
                    buffer = ''

                self.separated.append(
                    self.get_operator_class_by_symbol(
                        ch, index_in_separated_list)())
                index_in_separated_list += 1

        if buffer != '':
            self.separated.append(Operand(buffer))

        return self.separated

    def get_operator_class_by_symbol(
            self, symbol: str, index: int) -> Operator:
        """ Gets a symbol and an index, Returns the Operator class by the symbol
        (and by context - by using the index.)
        Re"""
        delimiter_classes = [
            cls for cls,
            sym in self.delimiter_symbols.items() if sym == symbol]
        if len(delimiter_classes) == 1:
            return delimiter_classes[0]

        classes = [cls for cls in self.operators_symbols.keys() if
                   self.operators_symbols[cls] == symbol]

        if len(classes) == 0:
            raise InvalidExpressionError("No operator found")

        if len(classes) == 1:
            return classes[0]

        if Subtract in classes or UnaryMinus in classes or MinusSign in classes:
            return self.get_minus_class(index)

        return None

    def get_minus_class(self, index):
        """ :return: the minus class based on the parsed list.
        :param index: the index of the current operator"""

        if index == 0:  # minus in the beginning is an UnaryMinus
            return UnaryMinus
        if type(self.separated[index - 1]) is UnaryMinus:
            return UnaryMinus

        if type(self.separated[index - 1]) is LeftParentheses:
            return UnaryMinus

        # Subtract if before there's an Operand or a Right Unary Sign
        if type(self.separated[index - 1]) is Operand or isinstance(
                self.separated[index - 1], RightUnaryOperator):
            return Subtract

        # MinusSign if before there's an Operator
        if (type(self.separated[index - 1]) in [operator_cls for operator_cls
                                                in operators_symbols if
                                                operator_cls is not UnaryMinus]):
            return MinusSign

        return Subtract


class ExpressionEvaluator:
    """
    An expression evaluator.
    A class for evaluating a list of expression elements.
    For example: [2, Add, 3, Multiply, 5] will return 17.
    """

    def __init__(self, parsed_exercise: list[ExpressionElement], debug: bool):
        self.parsed_exercise = parsed_exercise

        self.operators_symbols = operators_symbols
        self.delimiter_symbols = delimiter_symbols
        self.priorities = priorities
        self.all_symbols = set(self.operators_symbols.values()).union(
            set(self.delimiter_symbols.values()))

        self.debug = debug

    def evaluate_parsed_list(self):
        """ Modifies the parsed expression into one element expression, and returns its value """
        if len(self.parsed_exercise) == 0:
            raise InvalidExpressionError

        if len(self.parsed_exercise) == 1:
            if not isinstance(self.parsed_exercise[0], Operand):
                raise InvalidExpressionError
            else:
                return self.parsed_exercise[0].evaluate()

        while len(self.parsed_exercise) > 1:
            if self.debug:
                print(self.parsed_exercise)

            index_of_operator, index_of_right_parentheses = self.find_next_operator()
            if index_of_operator is None:
                raise InvalidExpressionError

            # update list
            self.set_operands_into_operator(
                index_of_operator, index_of_right_parentheses)

        try:
            return self.parsed_exercise[0].evaluate()  # only one element
        except AttributeError:
            raise MissingOperandError

    def set_operands_into_operator(
            self, operator_index: int, index_of_right_parentheses=None):
        """ Replaces the elements in the separated list with the new expression element """
        # for example:
        # 2   Mul   3   Add   1      (the exercise)
        # Mul  3   Add   1           (set 2 as expression_1)
        # Mul Add   1              (set 3 as expression_2)

        if index_of_right_parentheses is not None:  # creating a Parentheses Operator
            evaluator_in_parentheses = ExpressionEvaluator(
                self.parsed_exercise[operator_index +
                                     1:index_of_right_parentheses],
                self.debug
            )
            new_expression = evaluator_in_parentheses.evaluate_parsed_list()
            parentheses_operator = Parentheses()
            parentheses_operator.set_expression(Operand(new_expression))
            self.put_parentheses_operator(
                parentheses_operator,
                operator_index,
                index_of_right_parentheses)
            return

        operator = self.parsed_exercise[operator_index]
        operator_relative_indexes = operator.relative_expression_indexes

        # setting the elements to the operator.
        try:
            while not operator.has_all_elements():
                left_elements_popped = 0
                for relative_index in operator_relative_indexes:

                    index_to_pop = operator_index - left_elements_popped + relative_index
                    if index_to_pop < 0:
                        raise InvalidExpressionError
                    popped_element = self.parsed_exercise.pop(index_to_pop)
                    operator.add_expression(popped_element)
                    if relative_index < 0:
                        left_elements_popped += 1
            return
        except IndexError:
            raise InvalidExpressionError
        except AttributeError:
            raise MissingOperandError(operator.symbol)

    def put_parentheses_operator(self, parentheses_operator: Parentheses, index_of_left_parentheses: int,
                                 index_of_right_parentheses: int):
        """ Puts the parentheses expression element in the separated list and remove the previous expression """

        self.parsed_exercise[index_of_left_parentheses] = parentheses_operator
        for index_to_remove in range(
                index_of_left_parentheses + 1, index_of_right_parentheses + 1):
            self.parsed_exercise.pop(index_of_left_parentheses + 1)

    def find_next_operator(self):
        """ :return: the index of the highest priority symbol in exercise
            """

        index, index_of_right_parentheses = self.find_parentheses_by_order()
        if index is not None:
            return index, index_of_right_parentheses

        priority_values = sorted(list(self.priorities.keys()), reverse=True)

        for priority in priority_values:
            # finding the operator's index. Searching from the highest priority
            # to lowest.
            index, index_of_right_parentheses = self.find_operator_by_priority(
                priority)
            if index is not None:
                return index, index_of_right_parentheses

        return None, None

    def find_operator_by_priority(
            self, priority: int) -> tuple[int, None] | tuple[None, None]:
        """ Gets a list of operands classes, returns the index in the exercise
         Mathematical Order. If it found parentheses, returns also the right parentheses index in the exercise"""
        operators_classes = self.priorities[priority]

        return self.get_actual_index(operators_classes)

    def get_actual_index(self, operator_classes):
        """ Get the actual index in the exercise of the next operator, by priority
        :return: index of the next operator by priority"""

        operators_tuple = tuple(operator_classes)
        scan_left_to_right = False
        for cls in operator_classes:
            if cls.scanning_is_left_to_right:
                scan_left_to_right = True

        if scan_left_to_right:
            indexes = range(len(self.parsed_exercise))
        else:
            indexes = range(len(self.parsed_exercise) - 1, -1, -1)

        for index in indexes:
            element = self.parsed_exercise[index]
            if isinstance(
                    element, operators_tuple) and not element.has_all_elements():
                return index, None

        return None, None

    def find_parentheses_by_order(self):
        """ Finds the index of the highest priority symbol in exercise
        :return: index of the highest priority symbol in exercise, if exists"""

        last_left_parentheses = None
        last_right_parentheses = None
        for index, element in enumerate(self.parsed_exercise):
            if isinstance(element, LeftParentheses):
                last_left_parentheses = index
                continue

            if isinstance(element, RightParentheses):
                if last_left_parentheses is not None:
                    last_right_parentheses = index
                    return last_left_parentheses, last_right_parentheses

                else:
                    raise ParenthesesError("LEFT parentheses is missing!")

        if last_left_parentheses is not None:
            raise ParenthesesError("RIGHT parentheses is missing!")

        return None, None
