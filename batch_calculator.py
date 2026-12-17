"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
    """Return (status, result, error_code) for one calculati
    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """
    a_text = a_text.strip()
    b_text = b_text.strip()

    try:
        numA = float(a_text)
        numB = float(b_text)
    except ValueError:
        return ("ERROR", "", "INVALID_NUMBER")

    operation = operation.strip()
    if operation == "add":
        return("OK",  add(numA, numB), "")

    if operation == "multiply":
        return("OK", multiply(numA, numB), "")

    if operation == "divide":
        if numB != 0:
            return("OK", divide(numA, numB), "")
        else:
            return("ERROR", "", "DIVISION_BY_ZERO")

    if operation == "subtract":
        return("OK", subtract(numA, numB), "")

    else:
        return("ERROR", "", "UNKNOWN_OPERATION")
    raise NotImplementedError("Complete process_calculation for the coursework")
