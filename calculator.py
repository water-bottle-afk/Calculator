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

    def __init__(self, exercise: str = "", raise_exceptions: bool = False,
                 stdin=calc_stdin,
                 stdout=calc_stdout,
                 stderr=calc_stderr):

        self.output_func = None
        self.evaluator = None
        self.parser = None
        self.result = None
        self.exercise = exercise
        self.raise_exceptions = raise_exceptions

        self.stdin = stdin
        if self.stdin != calc_stdin:
            self.read_from_stdin()

        self.stdout = stdout
        self.stderr = stderr

        self.args = None

    def read_from_stdin(self):
        self.exercise = self.stdin.readline()

    def calculate(self):
        try:
            self.parser = ExpressionParser(self.exercise)
            self.evaluator = ExpressionEvaluator(self.parser.parse_exercise_to_list())
            self.result = self.evaluator.evaluate_parsed_list()

            self.args = []
            self.output_func = self.get_result
            return round(self.result, ROUNDING_FLOAT_DIGITS)

        except Exception as e:
            if self.raise_exceptions: raise e
            self.args = [str(e)]
            self.output_func = self.print_error

    def get_result(self):
        self.stdout.write(f"{self.exercise} = {self.result}\n")
        self.stdout.flush() # write it right away

    def print_error(self, error):
        self.stderr.write(f"ERROR: {error}\n")
        self.stderr.flush() # write it right away

    def get_output(self):
        self.output_func(*self.args)
