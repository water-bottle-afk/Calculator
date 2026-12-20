__author__ = "Nadav"
""" A main module. """

from calculator import Calculator


def entering_manually():
    while True:
        st = input("Enter exercise: ")
        calc = Calculator(st, raise_exceptions=True)
        calc.calculate()
        calc.get_output()


def entering_with_std_once(stdin_path='', stdout_path='', stderr_path=''):
    with (
        open(f"{stdin_path if stdin_path != '' else 'input.txt'}", "r") as stdin,
        open(f"{stdout_path if stdout_path != '' else 'output.txt'}", "w") as stdout,
        open(f"{stderr_path if stderr_path != '' else 'errors.txt'}", "w") as stderr,
    ):
        calc = Calculator(stdin=stdin, stdout=stdout, stderr=stderr)
        calc.calculate()
        calc.get_output()


def entering_with_std(forever: bool = False, stdin='', stdout='', stderr=''):
    if forever:
        while True:
            entering_with_std_once(stdin, stdout, stderr)

            answer = input("Press q to Exit calculating from the source...")
            if answer == "q":
                break
    else:
        entering_with_std_once(stdin, stdout, stderr)


if __name__ == "__main__":
    try:
        entering_manually()
    except PermissionError as e:
        print(f"PERMISSION ERROR {str(e)}", flush=True)
    # except Exception as e:
    #     print(f"ERROR {str(e)}", flush=True)
