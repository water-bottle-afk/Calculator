__author__ = "Nadav"

import pytest
from calculator import Calculator
from exceptions import CalcException


def calc(expression: str) -> float:
    """Evaluate an expression using the project's Calculator class."""
    return Calculator(expression, debug=False).calculate()


# ==============================================================================
# 1. INVALID EXPRESSIONS & ERROR HANDLING (שגיאות תחביר וחישוב לא מוגדר)
# ==============================================================================
INVALID_EXPRESSIONS = [
    # Empty / whitespace-only
    "",
    "   ",
    "\t\t\n",
    "\r\n  \t ",

    # Unary plus is forbidden (Section 3c & 6)
    "+2",
    "(+5)",
    "2++2",
    "2-+2",
    "2*+3",
    "2^+2",
    "2@+2",
    "~+3",

    # Missing operands / consecutive binary operators
    "*5",
    "/5",
    "^5",
    "%5",
    "$5",
    "&5",
    "@5",
    "5+",
    "5-",
    "5*",
    "5/",
    "5^",
    "5%",
    "5$",
    "5&",
    "5@",
    "2*^3",
    "5*/2",
    "3+*4",
    "2^^3",
    "2$$3",
    "2@@3",
    "2&&3",
    "2%%3",

    # Invalid characters & non-round brackets (Section 4 & 6)
    "abc",
    "2+x",
    "10+?",
    "2[3+4]",
    "{2+3}",
    "[3]+2",
    "{5}*2",
    "3,5+2",

    # Parentheses mismatches & missing operator (no implicit multiplication)
    "()",
    "(   )",
    "(())",
    "((2+3)",
    "(2+3))",
    ")2+3(",
    "2(3+4)",
    "(2+3)(4+5)",
    "(2+3)4",
    "3!(2+1)",

    # Malformed numbers
    ".",
    "..",
    "3..5",
    "2.3.4+1",
    ".5+2",

    # Tilde (~) syntax restrictions (Prefix unary operator, precedence 6)
    "3~",          # Tilde must be prefix, not postfix
    "3~--3",       # Missing binary operator between 3 and ~--3
    "4~@3",        # Tilde cannot appear after operand
    "~~3",         # Consecutive tildes forbidden (Section 5 & 6)
    "~-~3",        # Tilde followed by sign minus and tilde (Section 5 & 6)
    # Leading unary minus cannot be followed by tilde (Section 3b & 6)
    "-~3",
    # Leading unary minus sequence cannot be followed by tilde (Section 6)
    "--~3",
    "~",           # Standalone tilde
    "(~)",         # Tilde with no operand

    # Factorial (!) syntax restrictions (Postfix unary operator, precedence 6)
    "!3",          # Factorial must be postfix, not prefix
    "!(3+4)",      # Factorial must be postfix
    "!",           # Standalone factorial
    "(!)",         # Factorial with no operand
    "3!4",         # Missing operator after factorial
    "3!~",         # Invalid trailing tilde

    # Equal precedence (6) left-to-right interaction causing invalid factorial
    "~3!",         # Left-to-right: (~3) = -3, then (-3)! fails (Section 5 & 6)
    # Left-to-right: (~(--3)) = -3, then (-3)! fails (Section 5 & 6)
    "~--3!",

    # Sum of digits (#) syntax restrictions (Postfix unary operator,
    # precedence 6)
    "#123",        # Hash must be postfix, not prefix
    "#(3+4)",      # Hash must be postfix
    "#",           # Standalone hash
    "(#)",         # Hash with no operand
    "123#4",       # Missing operator after hash
    "123#~",       # Invalid trailing tilde
    "123#(2+1)",   # Missing operator (no implicit multiplication)

    # Equal precedence (6) left-to-right interaction causing invalid hash
    # Left-to-right: (~123) = -123, then (-123)# fails (negative number)
    "~123#",
    "~--123#",     # Left-to-right: (~(--123)) = -123, then (-123)# fails

    # Undefined mathematical operations (Division/modulo by zero, invalid
    # factorial, complex roots, negative #)
    "2/0",
    "10/(3-3)",
    "5/(2-1-1)",
    "8%0",
    "10%(4-2*2)",
    "(-3)!",       # Factorial of negative integer
    "(2-5)!",      # Factorial of negative expression result
    "(~3)!",       # Tilde turns 3 into -3, then factorial fails
    "2.5!",        # Factorial of non-integer float
    "(5/2)!",      # Factorial of non-integer result
    "(-123)#",     # Sum of digits of negative integer
    "(2-5)#",      # Sum of digits of negative expression result
    "(~123)#",     # Tilde turns 123 into -123, then # fails
    "(-2.3)#",     # Negative float
    "(-4)^0.5",    # Even root of negative number (non-real)
    "(-9)^(1/2)",  # Square root of negative number
    "(-8)^(1/4)",  # Fourth root of negative number
    "0^-2",        # Zero to negative power (division by zero)
    "0^(-1)",      # Zero to negative power
]


@pytest.mark.parametrize("expression", INVALID_EXPRESSIONS)
def test_invalid_expressions_raise_error(expression: str) -> None:
    with pytest.raises(CalcException):
        calc(expression)


# ==============================================================================
# 2. SIMPLE VALID EXPRESSIONS (כל האופרטורים ושלושת סוגי המינוס)
# ==============================================================================
SIMPLE_VALID_CASES = [
    # All 9 binary operators
    ("2+3", 5),
    ("10-4", 6),
    ("6*7", 42),
    ("15/3", 5),
    ("7/2", 3.5),
    ("2^3", 8),
    ("10%3", 1),
    ("7.5%2", 1.5),
    ("7$2", 7),
    ("4&9", 4),
    ("4@2", 3),

    # Unary operators: Tilde (~ is prefix, prec 6) and Factorial (! is
    # postfix, prec 6)
    ("~3", -3),
    ("~0", 0),
    ("~-3", 3),
    ("~--3", -3),
    ("~---3", 3),
    ("~(3+4)", -7),
    ("2+~3", -1),
    ("2*~3", -6),
    ("2^~3", 0.125),
    ("3@~4", -0.5),
    ("3!", 6),
    ("0!", 1),
    ("1!", 1),
    ("5!", 120),
    ("(3+2)!", 120),
    ("3!!", 720),       # (3!)! = 6! = 720

    # Sum of digits (#): postfix unary operator, precedence 6 (positive
    # numbers only)
    ("123#", 6),        # 1+2+3 = 6
    ("99##", 9),        # 9+9 = 18 -> 1+8 = 9
    ("2.3#", 5),        # 2+3 = 5
    ("0#", 0),          # 0 = 0
    ("0.0#", 0),        # 0+0 = 0
    ("7#", 7),          # Single digit
    ("1000#", 1),       # Zeros don't change sum
    ("12.34#", 10),     # 1+2+3+4 = 10
    ("12.34##", 1),     # 1+2+3+4 = 10 -> 1+0 = 1
    ("999###", 9),      # 27 -> 9 -> 9
    ("(10+23)#", 6),    # 33# = 6
    ("(1.5+1.8)#", 6),  # 3.3# = 6

    # Minus interaction with # (prec 6 > leading unary minus prec 2.5)
    ("-123#", -6),      # -(123#) = -(1+2+3) = -6
    ("--123#", 6),      # -(-(123#)) = 6
    ("-99##", -9),      # -(99##) = -9
    ("-2.3#", -5),      # -(2.3#) = -5
    ("~(123#)", -6),    # Explicit parens: ~(6) = -6
    ("(~-123)#", 6),    # ~(-123) = 123 -> 123# = 6

    # Combination with factorial (!) (both prec 6, left-to-right)
    ("3!#", 6),         # (3!)# = 6# = 6
    ("4!#", 6),         # (4!)# = 24# = 2+4 = 6
    ("5!#", 3),         # (5!)# = 120# = 1+2+0 = 3
    ("123#!", 720),     # (123#)! = 6! = 720
    ("99##!", 362880),  # (99##)! = 9! = 362880

    # Precedence 6 interaction (Tilde & Factorial, left-to-right)
    ("~(3!)", -6),      # Explicit parentheses: -(3!) = -6
    ("(~-3)!", 6),      # ~(-3) = 3 -> 3! = 6
    ("3!@7", 6.5),      # 3! = 6 (prec 6) -> 6@7 = 6.5 (prec 5)
    ("~3+6", 3),        # (-3) + 6 = 3

    # Minus Type A: Binary Subtraction (prec 1)
    ("2-3", -1),
    ("2--3", 5),
    ("2---3", -1),
    ("10-3-2", 5),

    # Minus Type B: Leading Unary Minus (prec 2.5: above *,/ (2), below ^ (3),
    # %,$,&,@ (4-5))
    ("-5", -5),
    ("--5", 5),
    ("---5", -5),
    ("-2^2", -4),       # ^ (3) before unary - (2.5) -> -(2^2) = -4
    ("--2^2", 4),       # -(-(2^2)) = 4
    ("(-2^2)", -4),     # Inside parens starts a new expression -> -(2^2) = -4
    ("-5-3*5", -20),
    ("-(3+4)", -7),
    ("--(3+4)", 7),
    ("-5$-2", -5),      # $ (5) before unary - (2.5) -> -(5 $ -2) = -5
    ("-5&-2", 2),       # & (5) before unary - (2.5) -> -(5 & -2) = -(-2) = 2
    ("-4@4", -4),       # @ (5) before unary - (2.5) -> -(4 @ 4) = -4

    # Minus Type C: Sign Minus after an operator (binds directly to operand,
    # prec 7)
    ("2+-2", 0),
    ("2+--3", 5),
    ("2+---3", -1),
    ("2*-(3+4)", -14),
    ("2--(3+4)", 9),
    ("2+--(3+4)", 9),
    ("2+-2^2", 6),      # Sign minus (7) binds to 2 -> (-2)^2 = 4 -> 2+4 = 6
    ("2^--2", 4),       # Sign minuses (7) bind to 2 -> 2^2 = 4
    ("2^-3", 0.125),    # Sign minus (7) binds to 3 -> 2^(-3) = 0.125
    ("2*--3", 6),
    ("2*-3", -6),
    ("(-3)^2", 9),
    ("2^(-3)", 0.125),
    ("2^(-2)+2", 2.25),

    # Whitespace & formatting
    ("  2 \t + \n 3  ", 5),
    ("\t(  10  -  4  )\t*\t2\t", 12),
]


@pytest.mark.parametrize("expression, expected", SIMPLE_VALID_CASES)
def test_simple_valid_expressions(expression: str, expected: float) -> None:
    assert calc(expression) == pytest.approx(expected, rel=1e-9, abs=1e-12)


# ==============================================================================
# 3. ASSIGNMENT PART B EXPLICIT EXAMPLES
# ==============================================================================
ASSIGNMENT_EXAMPLES = [
    ("2+--(3+4)*2^2-6/3", 28),
    ("((2+3)*4)-(6/2)+5^2", 42),
    ("10+2*(3+4)-(8%3)^2", 20),
    ("2+(-2)^2*(3+1)", 18),
]


@pytest.mark.parametrize("expression, expected", ASSIGNMENT_EXAMPLES)
def test_part_b_examples(expression: str, expected: float) -> None:
    assert calc(expression) == pytest.approx(expected, rel=1e-9, abs=1e-12)


# ==============================================================================
# 4. PRECEDENCE & LEFT-TO-RIGHT ASSOCIATIVITY EDGE CASES
#    (Higher precedence value executes first: 7 > 6 > 5 > 4 > 3 > 2.5 > 2 > 1)
# ==============================================================================
PRECEDENCE_AND_ASSOCIATIVITY_CASES = [
    # Same precedence must be evaluated strictly left-to-right
    ("2^3^2", 64),          # (2^3)^2 = 8^2 = 64 (NOT 2^(3^2) = 512)
    ("2*8/4", 4),           # (2*8)/4 = 4
    ("24/6*2", 8),          # (24/6)*2 = 8 (NOT 24/(6*2) = 2)
    ("10-4+3", 9),          # (10-4)+3 = 9 (NOT 10-(4+3) = 3)
    ("10@4$8", 8),          # Prec 5 left-to-right: (10@4)$8 = 7$8 = 8
    ("10$4@8", 9),          # Prec 5 left-to-right: (10$4)@8 = 10@8 = 9
    ("10&4@8", 6),          # Prec 5 left-to-right: (10&4)@8 = 4@8 = 6
    ("10@4&8", 7),          # Prec 5 left-to-right: (10@4)&8 = 7&8 = 7

    # Cross-precedence interactions (Higher number = higher priority!)
    ("2+3*4^2", 50),        # ^ (3) -> 16, * (2) -> 48, + (1) -> 50
    ("10%4^2", 4),          # % (4) before ^ (3) -> (10%4)^2 = 2^2 = 4
    ("10^2%7", 100),        # % (4) before ^ (3) -> 10^(2%7) = 10^2 = 100
    ("10%3$2", 1),          # $ (5) before % (4) -> 10%(3$2) = 10%3 = 1
    ("2+3!^2", 38),         # ! (6) -> 6, ^ (3) -> 36, + (1) -> 38
    ("2*3!+4", 16),         # ! (6) -> 6, * (2) -> 12, + (1) -> 16
    ("~2^3", -8),           # ~ (6) -> -2, ^ (3) -> (-2)^3 = -8
    ("~2^2", 4),            # ~ (6) -> -2, ^ (3) -> (-2)^2 = 4 (Contrast with -2^2 = -4!)
    ("-6/3", -2),           # Unary - (2.5) before / (2) -> (-6)/3 = -2
    ("-3*4", -12),          # Unary - (2.5) before * (2) -> (-3)*4 = -12

    # Sum of digits (#, prec 6) cross-precedence interactions
    ("2+123#^2", 38),       # # (6) -> 6, ^ (3) -> 36, + (1) -> 38
    ("123#*2+4", 16),       # # (6) -> 6, * (2) -> 12, + (1) -> 16
    ("2^123#", 64),         # # (6) -> 6, ^ (3) -> 2^6 = 64
    ("123#@10", 8),         # # (6) -> 6, @ (5) -> 6@10 = 8
    ("123#$2", 6),          # # (6) -> 6, $ (5) -> 6$2 = 6
    ("123#&2", 2),          # # (6) -> 6, & (5) -> 6&2 = 2
    ("100%123#", 4),        # # (6) -> 6, % (4) -> 100%6 = 4
    ("-123#^2", -36),       # # (6) -> 6, ^ (3) -> 36, unary - (2.5) -> -36
]


@pytest.mark.parametrize("expression, expected",
                         PRECEDENCE_AND_ASSOCIATIVITY_CASES)
def test_precedence_and_associativity(
        expression: str, expected: float) -> None:
    assert calc(expression) == pytest.approx(expected, rel=1e-9, abs=1e-12)


# ==============================================================================
# 5. COMPLEX EXPRESSIONS (30 expressions, each >= 20 characters)
# ==============================================================================
COMPLEX_EXPRESSIONS = [
    # 1
    ("2 + --(3 + 4) * 2 ^ 2 - 6 / 3", 28.0),
    # 2
    ("((2 + 3) * 4) - (6 / 2) + 5 ^ 2", 42.0),
    # 3
    ("10 + 2 * (3 + 4) - (8 % 3) ^ 2", 20.0),
    # 4
    ("2 + (-2) ^ 2 * (3 + 1) + 10 @ 20", 33.0),
    # 5: Deeply nested parentheses with unary and sign minuses
    ("(((10 - 3) * 2) + --(4 * 5)) / 2", 17.0),
    # 6: Left-to-right exponentiation combined with factorial and max
    ("(2 ^ 3 ^ 2) - (4! * 2) + (15 $ 20)", 36.0),
    # 7: Tilde prefix with parentheses, modulo, and average
    ("~(3 + 5) * 2 + (17 % 5) @ (10 & 6)", -12.0),
    # 8: Multiple sign minuses and subtraction minuses in sequence
    ("100 - --50 + ---25 * 2 - (10 / -2)", 5.0),
    # 9: Real numbers (floats) across multiple operators
    ("(12.5 * 2.4) - (7.5 / 2.5) + (3.2 $ 4.8)", 31.8),
    # 10: Factorial on expression result combined with min/max/avg
    ("((10 - 6)! / 8) + ((12 & 9) @ (3 $ 7))", 11.0),
    # 11: Leading unary minus before power vs sign minus after operator
    ("-2 ^ 4 + 2 + -2 ^ 4 + (3 * 5) - 10", 7.0),
    # 12: Equal precedence chain ($, &, @) evaluated strictly left-to-right
    ("(20 @ 10) $ 12 & 18 @ 6 + (3 * 4)", 22.5),
    # 13: Tilde negating a negative-signed operand inside complex expression
    ("(~-4)! + (100 / (2 ^ 2)) - (7 % 4) * 3", 40.0),
    # 14: Heavy whitespace, tabs, and newlines
    ("  \t ( 15 + 25 ) \t / \n ( 2 ^ 3 ) + ( 9 $ 4 ) * 2  ", 23.0),
    # 15: Negative powers resulting in fractions
    ("(2 ^ -3) * 16 + (4 ^ -2) * 32 + 10.5", 14.5),
    # 16: Nested factorials and powers
    ("((2 + 1)!) ^ 2 - (5! / 10) + (8 & 12)", 32.0),
    # 17: Complex interaction of modulo, power, and sign minus
    ("25 % (2 ^ 3) + --(6 * 3) - (18 / ---3)", 25.0),
    # 18: Multiple nested unary minuses inside parentheses
    ("-( -( 3 + 4 ) * 2 ) + ( -5 ^ 2 ) + 20", 9.0),
    # 19: Combining all 9 binary operators in one valid expression
    ("(((10 + 5 - 3) * 4 / 6) ^ 2 % 10) $ 2 & 8 @ 4", 6.0),
    # 20: Tilde on parenthesized sub-expression with factorial
    ("~(2 * 3) + ((10 / 2)!) - (14 @ 6) * 2", 94.0),
    # 21: Zero factorial edge case inside complex arithmetic
    ("(0! + 1! + 2! + 3!) * (100 $ 50) / 25", 40.0),
    # 22: Long chain of additions, subtractions, and sign minuses
    ("50 - 10 + -15 - --20 + ---5 + (8 * 2)", 16.0),
    # 23: Fractional exponents (roots of positive numbers)
    ("(16 ^ 0.5) + (27 ^ (1 / 3)) * 4 - (9 & 5)", 11.0),
    # 24: Double factorial ((3!)!) divided by product
    ("((1 + 2)!!) / (10 * 8) + (15 % 4) ^ 3", 36.0),
    # 25: Interaction between unary minus (2.5) and $, &, @ (5) vs * (2)
    ("(-10 @ 20) + (-3 * 4) - (-8 $ -2) + 50", 31.0),
    # 26: Sum of digits (#) chained with negative sign and power
    ("-123# + (99## * 2) - (2.3# ^ 2)", -13.0),
    # 27: Sum of digits (#) interacting with factorial (!) and min/max/avg
    ("((5!#)! + 123#) / (99## & 3) + (12.34# @ 6)", 12.0),
    # 28: Multiple # operators with floats and parentheses
    ("((19.5 + 10.5)#) ^ 2 + (999## - 2.3#)", 13.0),
    # 29: Combining # with unary ~ inside explicit parens and modulo
    ("~(123#) + (456# % 4) + (1000# * 10)", 7.0),
    # 30: Deep expression with #, !, ~, ^, %, $, &, @
    ("((23#)! / 10) + ((12.34## + 5) $ 4) - (-99##)", 27.0),
]


@pytest.mark.parametrize("expression, expected", COMPLEX_EXPRESSIONS)
def test_complex_expressions(expression: str, expected: float) -> None:
    assert len(expression) >= 20, f"Expression too short ({
        len(expression)} chars): {expression}"
    assert calc(expression) == pytest.approx(expected, rel=1e-9, abs=1e-12)
