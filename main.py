__author__ = "Nadav"
""" A main module. """

from calculator import Calculator
from calc_config import STDIN_FILE, STDOUT_FILE, STDERR_FILE

def entering_manually():
    """ A manually entered exercises. """
    while True:
        try:
            st = input("Enter exercise: ")
        except KeyboardInterrupt:
            break
        calc = Calculator(st)
        calc.calculate()
        calc.get_output()


def entering_with_std_once(stdin_path:str, stdout_path:str, stderr_path:str):
    """ Entering exercises with a standard input, output, errors. """
    if len({stdin_path, stdout_path, stderr_path}) < 3:
        raise ValueError("stdin stdout and stderr must be different!")

    with (
        open(stdin_path, "r") as stdin,
        open(stdout_path, "w") as stdout,
        open(stderr_path, "w") as stderr,
    ):
        calc = Calculator(stdin=stdin, stdout=stdout, stderr=stderr)
        calc.calculate()
        calc.get_output()


def entering_with_std(forever: bool = False, stdin_path:str=STDIN_FILE,
                      stdout_path:str=STDOUT_FILE, stderr_path:str=STDERR_FILE):
    """ Entering exercises with a standard input, output, errors. """
    if forever:
        while True:
            entering_with_std_once(stdin_path, stdout_path, stderr_path)

            answer = input("Press q to Exit calculating from the source...")
            if answer == "q":
                break
    else:
        entering_with_std_once(stdin_path, stdout_path, stderr_path)


if __name__ == "__main__":
    try:
        entering_manually()
        # entering_with_std()
    except PermissionError as e:
        print(f"PERMISSION ERROR {str(e)}", flush=True)
    except Exception as e:
        print(f"ERROR {str(e)}", flush=True)
