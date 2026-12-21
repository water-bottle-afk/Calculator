__author__ = "Nadav"

from logging import DEBUG

""" A module for the calculator. """

from calc_config import calc_stdin, calc_stdout, calc_stderr, ROUNDING_FLOAT_DIGITS, DEBUG
from parse import ExpressionParser, ExpressionEvaluator
from exceptions import NotARealNumberException, ResultExceedsLimit


class Calculator:
    """ A class for the calculator.
        gets the expression (str),
        stdin, stdout, stderr.
        evaluates the expression and returns the result.
        """

    def __init__(self, exercise: str = "",
                 debug: bool = DEBUG,
                 raise_exceptions: bool = False,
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
        self.debug = debug
        self.args = None

    def read_from_stdin(self):
        """ handles the input from the stdin. """
        self.exercise = self.stdin.readline()

    def calculate(self):
        """ calculates the expression and returns the result.
         :returns: the result of the calculation."""
        try:
            self.parser = ExpressionParser(self.exercise)
            self.evaluator = ExpressionEvaluator(self.parser.parse_exercise_to_list(),
                                                 debug=self.debug)
            self.result = self.evaluator.evaluate_parsed_list()

            self.args = []
            self.output_func = self.get_result

            if isinstance(self.result, complex):
                raise NotARealNumberException

            if int(self.result) != self.result:  # if result is float
                self.result = round(self.result, ROUNDING_FLOAT_DIGITS)
            else:
                self.result = int(self.result)
            return self.result

        except (OverflowError, ValueError) as e:
            if self.raise_exceptions:
                raise ResultExceedsLimit

            self.args = [str(ResultExceedsLimit())]
            self.output_func = self.print_error

        except Exception as e:
            if self.raise_exceptions:
                raise e
            self.args = [str(e)]
            self.output_func = self.print_error

    def get_result(self):
        """ outputs the result of the calculation. """
        try:
            self.stdout.write(f"{self.exercise} = {self.result}\n")
            self.stdout.flush()  # write it right away

        except (OverflowError, ValueError) as e:
            if self.raise_exceptions:
                raise ResultExceedsLimit

            self.args = [str(ResultExceedsLimit())]
            self.output_func = self.print_error
            self.output_func(*self.args)

    def print_error(self, error):
        """ outputs the Error of the calculation (using the stderr) """

        self.stderr.write(f"ERROR: {error}\n")
        self.stderr.flush()  # write it right away

    def get_output(self):
        """ outputs the output of the calculation. """
        self.output_func(*self.args)
