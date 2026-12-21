# Calculator

A modular mathematical calculator written in Python from scratch, featuring an expression-tree-based parsing and evaluation engine, support for operator precedence, associativity, unary operators (prefix and postfix), detailed error handling, and support for both CLI and file-based I/O.

## Key Features
- **Independent Parsing and Evaluation Engine (`ExpressionParser` & `ExpressionEvaluator`):** Tokenizes expressions and evaluates them according to operator precedence and scan direction (`scanning_is_left_to_right`).
- **Modular Architecture (OOP / SOLID):** A clear class hierarchy (`ExpressionElement` → `Operator` → `BinaryOperator` / `UnaryOperator` → `LeftUnaryOperator`, `RightUnaryOperator`) with dynamic operator registration via `OPERATORS` and `priorities`, so adding a new operator requires minimal changes.
- **Detailed Exception Handling:** A dedicated exception hierarchy (`exceptions.py`) covering division/modulo by zero, factorial of negative or decimal numbers, sum of digits of negative numbers, invalid parentheses, missing operands/operators, and complex numbers.
- **Two I/O Modes:**
  - Interactive input via the command line (CLI).
  - Batch processing from files (`input.txt`, `output.txt`, `errors.txt`), with support for a `raise_exceptions=True` flag for automated testing.

## Project Structure
- `main.py` — Program entry point (manual mode / file mode).
- `calculator.py` — The `Calculator` class managing the calculation, `CalculatorIO` class managing the input and output flow.
- `parse.py` — `ExpressionParser` and `ExpressionEvaluator`.
- `operators.py` — Implementation of operand and operator classes and their dynamic registration.
- `abstract_classes.py` — Abstract base classes (`ExpressionElement`, `Operator`, `BinaryOperator`, `UnaryOperator`, etc.).
- `calc_config.py` — Centralized configuration (symbols, priorities, default file paths, and rounding precision).
- `exceptions.py` — Custom exception classes for the calculator.
- `calc_test.py` — Comprehensive test suite (250 tests using `pytest`).

## Usage

### Interactive Mode (CLI)
```bash
python main.py