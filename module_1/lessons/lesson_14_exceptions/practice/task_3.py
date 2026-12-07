"""
Task 3 — Validate positional arguments

In lesson 9, you wrote arg_rules, a decorator that checked arguments to create_slogan, printed a reason and returned
 False when a rule was broken. Now use exceptions for the validation.

Write a parameterized decorator string_arg_rules that checks the positional arguments of any decorated function.
Unlike arg_rules, the type is no longer a parameter: every positional argument must be a string.
Add the exclude rule. Raise exceptions instead of printing a message and returning False.

The decorator accepts three arguments:

max_length — an integer specifying the maximum string length;
contains — a tuple of substrings each argument must contain; empty by default;
exclude — a tuple of substrings each argument must not contain; empty by default.
If a check fails, raise TypeError or ValueError with a clear message before the decorated function starts running.
Test the decorator on several functions with different arguments.

from functools import wraps


def string_arg_rules(max_length=1, contains=(), exclude=()):
    pass


@string_arg_rules(max_length=15, contains=('05', '@'), exclude=("S", 's'))
def create_slogan(name: str) -> str:
    return f"{name} drinks pepsi in his brand new BMW!"


if __name__ == "__main__":
    create_slogan('peter@05')  # ok
    create_slogan('peter@06')  # ValueError: Arguments must contain '05'
    create_slogan('Seter@05')  # ValueError: Arguments must not contain 'S'
"""
import functools

def string_arg_rules(max_length=1, contains=(), exclude=()):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for text in args:
                if not isinstance(text, str):
                    raise ValueError(f"ValueError: Arguments must be string, provided {text}")
                if len(text) == 0 or len(text) > max_length:
                    raise ValueError(f"ValueError: Arguments length 0 or more than {max_length}")
                # if not all(req in text for req in contains):
                #     raise ValueError(f"ValueError: Arguments must contain {contains}")
                for req in contains:
                    if req not in text:
                        raise ValueError(f"ValueError: Arguments must contain {req}")
                # if any(excl in text for excl in exclude):
                #     raise ValueError(f"ValueError: Arguments must not contain {exclude}")
                for excl in exclude:
                    if excl in text:
                        raise ValueError(f"ValueError: Arguments must not contain {excl}")

            return func(*args, **kwargs)

        return wrapper

    return decorator

@string_arg_rules(max_length=15, contains=('05', '@'), exclude=("S", "s"))
def create_slogan(name: str) -> str:
    return f"{name} drinks pepsi in his brand new BMW!"

@string_arg_rules(max_length=10, contains=('@', '06'), exclude=("P", "p"))
def create_slogan_1(name: str) -> str:
    return f"{name} drinks pepsi in his brand new BMW!"

if __name__ == "__main__":
    cases = (
        ("create_slogan('peter@05')", lambda: create_slogan("peter@05")),
        ("create_slogan('peter@05peter@05peter@05')", lambda: create_slogan("peter@05peter@05peter@05")),
        ("create_slogan('peter@06')", lambda: create_slogan("peter@06")),
        ("create_slogan('Seter@06')", lambda: create_slogan("Seter@06")),
        ("create_slogan(111)", lambda: create_slogan(111)),
        ("create_slogan_1('peter@06')", lambda: create_slogan_1("peter@06")),
        ("create_slogan_1('peter@05peter@05peter@05')", lambda: create_slogan_1("peter@05peter@05peter@05")),
        ("create_slogan_1('seter@06')", lambda: create_slogan_1("seter@06")),
        ("create_slogan_1('Customer@06')", lambda: create_slogan_1("Customer@06")),
    )

    for label, call in cases:
        try:
            print(f"[{label}] -> {call()}")
        except (TypeError, ValueError) as e:
            print(f"[{label}] -> {type(e).__name__}: {e}")


