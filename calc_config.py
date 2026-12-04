__author__ = "Nadav"

from sys import stdin, stdout, stderr

""" A module for configuration. """

HIGHEST_PRIORITY = 8
LOWEST_PRIORITY = 1

ADD_SYMBOL = '+'
ADD_PRIORITY = 1
SUBTRACT_SYMBOL = '-'
SUBTRACT_PRIORITY = 1
MULTIPLY_SYMBOL = '*'
MULTIPLY_PRIORITY = 2
DIVIDE_SYMBOL = '/'
DIVIDE_PRIORITY = 2
RIGHT_PARENTHESIS_SYMBOL = '('
LEFT_PARENTHESIS_SYMBOL = ')'
FACTORIAL_SYMBOL = '!'
FACTORIAL_PRIORITY = 6
TILDA_SYMBOL = '~'
TILDA_PRIORITY = 6
MODULO_SYMBOL = '%'
MODULO_PRIORITY = 4
POWER_SYMBOL = '^'
POWER_PRIORITY = 3
MAX_SYMBOL = '$'
MAX_PRIORITY = 5
MIN_SYMBOL = '&'
MIN_PRIORITY = 5
AVERAGE_SYMBOL = '@'
AVERAGE_PRIORITY = 5

priorities = {
    8: [RIGHT_PARENTHESIS_SYMBOL, LEFT_PARENTHESIS_SYMBOL],
    6: [FACTORIAL_SYMBOL, TILDA_SYMBOL],
    5: [AVERAGE_SYMBOL, MIN_SYMBOL, MAX_SYMBOL],
    4: [MODULO_SYMBOL],
    3: [POWER_SYMBOL],
    2: [MULTIPLY_SYMBOL, DIVIDE_SYMBOL],
    1: [ADD_SYMBOL, SUBTRACT_SYMBOL],
}

all_symbols = []
for values in priorities.values():
    for value in values:
        all_symbols.append(value)

calc_stdin = stdin
calc_stdout = stdout
calc_stderr = stderr
