"""
Choose a real-life rule: a wallet balance cannot go below zero, a booking cannot be in the past, or a password must
contain at least 8 characters.

Write a function that checks the rule and raises a custom exception when it is broken: class SomethingWrong(Exception):
pass, then raise SomethingWrong("...") with a clear message.
Write a second function that calls the first inside try / except SomethingWrong and responds with a clear
message instead of showing the user a traceback.
Add a finally block that prints something in every case. Check that it runs when an exception is raised.
AI part: ask AI to add error handling to the first function. Paste its response unchanged as a comment.
In two or three sentences, explain which exceptions its version catches unnecessarily, what the handler would hide
if a variable name had a typo, and what you would change before using it in a real project.
"""
from functools import partial

class SomethingWrong(Exception):
    pass

def rule_pass(password = "", length = 8):
    password = str(password)
    if len(password) < length:
        raise SomethingWrong(f"Your password must contain at least {length} characters.")

    return True

def validate_rule_pass(password = "", length = 8):
    try:
        rule_pass(password, length)
    except SomethingWrong as e:
        return f"Please us password at least {length} characters. Error: {e}"
    finally:
        print(f"Hello, I'm finally")

    return True

if __name__ == "__main__":
    calls = (
        partial(rule_pass, ""),
        partial(rule_pass, 111),
        partial(rule_pass, None),
        partial(rule_pass, "fgt", 5),
        partial(rule_pass, "pter@05"),
        partial(rule_pass, "peter@05peter@05peter@05"),
        partial(validate_rule_pass, "2rfse"),
    )

    for call in calls:
        target_name = call.func.__name__
        args_repr = ", ".join(repr(a) for a in call.args)
        try:
            result = call()
            print(f"{target_name}({args_repr}) -> {result!r}")
        except (SomethingWrong) as e:
            print(f"{target_name}({args_repr}) -> {type(e).__name__}: {e}")

"""
AI part: ask AI to add error handling to the first function. Paste its response unchanged as a comment.
In two or three sentences, explain which exceptions its version catches unnecessarily, what the handler would hide
if a variable name had a typo, and what you would change before using it in a real project.
Answer:
# AI response:
# Here is the function with default error handling:
#
# def rule_pass(password="", length=8):
#     try:
#         if len(password) < length:
#             raise ValueError(f"Your password must contain at least {length} characters.")
#         return True
#     except Exception as e:
#         raise ValueError(f"Password check failed: {e}")

I think need add password validation by type, symbols because we can use any parameters in the password field, injection
"""