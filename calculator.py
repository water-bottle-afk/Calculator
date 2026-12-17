__author__ = "Nadav"

""" A module for the calculator. """

from calc_config import calc_stdin, calc_stdout, calc_stderr, ROUNDING_FLOAT_DIGITS
from parse import ExpressionParser, ExpressionEvaluator
from exceptions import *


class Calculator:
    """ A class for the calculator.
        gets the expression (str),
        stdin, stdout, stderr.
        evaluates the expression and returns the result.
        """

    def __init__(self, exercise: str,
                 stdin=calc_stdin,
                 stdout=calc_stdout,
                 stderr=calc_stderr):

        self.exercise = exercise
        self.stdin = stdin
        self.stdout = stdout
        self.stderr = stderr
        self.stdin = stdin
        self.stdout = stdout
        self.stderr = stderr
        self.parser = ExpressionParser(self.exercise)
        self.evaluator = ExpressionEvaluator(self.parser.parse_exercise_to_list())
        self.result = self.evaluator.evaluate_parsed_list()

    def calculate(self):
        return round(self.result, ROUNDING_FLOAT_DIGITS)
