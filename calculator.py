__author__ = "Nadav"

from logging import raiseExceptions

""" A module for the calculator. """

from calc_config import calc_stdin, calc_stdout, calc_stderr, ROUNDING_FLOAT_DIGITS, DEBUG
from parse import ExpressionParser, ExpressionEvaluator
from exceptions import NotARealNumberException, ResultExceedsLimit


class Calculator:
    """ A class for the calculator.
        gets the expression (str),
        evaluates the expression and returns the result.
        """

    def __init__(self, exercise: str = "",
                 debug: bool = DEBUG):

        self.evaluator = None
        self.parser = None
        self.result = None
        self.exercise = exercise
        self.debug = debug

    def calculate(self):
        """ calculates the expression and returns the result.
         :returns: the result of the calculation."""

        self.parser = ExpressionParser(self.exercise)
        self.evaluator = ExpressionEvaluator(self.parser.parse_exercise_to_list(),
                                             debug=self.debug)

        self.result = self.evaluator.evaluate_parsed_list()

        try:
            if isinstance(self.result, complex):
                raise NotARealNumberException

            if int(self.result) != self.result:  # if result is float
                self.result = round(self.result, ROUNDING_FLOAT_DIGITS)
            else:
                self.result = int(self.result)
            return self.result

        except (OverflowError, ValueError):
            raise ResultExceedsLimit()


class CalculatorIO:
    """ A class for the IO the calculator. """

    def __init__(self,
                 stdin=calc_stdin,
                 stdout=calc_stdout,
                 stderr=calc_stderr,
                 raise_exceptions: bool = False):

        self.calculator = None
        self.stdin = stdin
        self.stdout = stdout
        self.stderr = stderr
        self.raise_exceptions = raise_exceptions
        self.exercise = ""
        self.result = None

    def run_from_stdin(self):
        """ handles the input from the stdin. """
        self.exercise = self.stdin.readline()
        self.run(self.exercise)

    def run(self, exercise: str = ""):
        try:
            self.exercise = exercise

            self.calculator = Calculator(exercise)
            self.calculator.calculate()
            self.result = self.calculator.result
            self.write_output()
        except Exception as e:
            if self.raise_exceptions:
                raise e
            self.write_error(str(e))

    def write_output(self):
        """ outputs the result of the calculation. """
        try:
            self.stdout.write(f"{self.exercise} = {self.result}\n")
            self.stdout.flush()
        except (OverflowError, ValueError):
            if self.raise_exceptions:
                raise ResultExceedsLimit()
            self.write_error(str(ResultExceedsLimit()))

    def write_error(self, error_msg: str):
        """ outputs the Error of the calculation (using the stderr) """

        self.stderr.write(f"ERROR: {error_msg}\n")
        self.stderr.flush()
