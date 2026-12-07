"""
Task 4 — An operation factory that rejects invalid input

In lesson 9, you wrote operation_mapper: it takes an operation string ("+", "-", "/", "*", "**") and returns
a function that applies it to two numbers. Now remove the assumption that only these five strings are supplied.
 Use your lesson 9 file or start with this skeleton:

def operation_mapper(operation):
    pass


print(operation_mapper("+")(1, 2))   # 3
print(operation_mapper("**")(2, 10)) # 1024
print(operation_mapper("%"))         # should not silently fail — see below
- Make operation_mapper raise ValueError with a clear message for any other operation. If your lesson
9 version stored operations in a dictionary, explain in a comment which exception occurred before and why an explicit
ValueError is better.
- Call the returned function with a zero divisor: operation_mapper("/")(1, 0). Explain in a comment whether
operation_mapper or its caller should handle this error, and why.
"""
def _add(a, b):
    return a + b

def _subtract(a, b):
    return a - b

def _multiply(a, b):
    return a * b

def _divide(a, b):
    if b == 0:
        raise ZeroDivisionError(f"Деление на ноль")
    return a / b  # всегда возвращает float

def _power(a, b):
    return a ** b

_OPERATIONS = {
    "+": _add,
    "-": _subtract,
    "/": _divide,
    "*": _multiply,
    "**": _power,
}

def operation_mapper(operation):
    if operation not in _OPERATIONS:
        raise ValueError(f"Unsupported operation: {operation!r}") #better than KeyError because it's clear and doesn't provide information about realization and logic
    return _OPERATIONS[operation]

if __name__ == "__main__":
    cases = (
        ("operation_mapper('+')(1, 2)", lambda: operation_mapper("+")(1, 2)),
        ("operation_mapper('**')(2, 10)", lambda: operation_mapper("**")(2, 10)),
        ("operation_mapper('%')", lambda: operation_mapper("%")),
        ("operation_mapper('/')(1, 0)", lambda: operation_mapper("/")(1, 0)),#operation_mapper() only work with operation and doesn't have parameters for validation
        ("operation_mapper('**')(2, 10, 3)", lambda: operation_mapper("**")(2, 10, 3)),
    )

    for label, call in cases:
        try:
            print(f"[{label}] -> {call()}")
        except (ValueError, ZeroDivisionError, TypeError) as e:
            print(f"[{label}] -> {type(e).__name__}: {e}")