"""
Task 5. Argument rules
Write a decorator 'arg_rules' that validates positional arguments passed to the function.
A decorator should take 3 arguments:
type_: str
max_length: 15
contains: [] - list of symbols that an argument should contain

If any of the rules' checks returns False, the function should return False and print the reason it failed; otherwise,
return the result.

def arg_rules(type_: type, max_length: int, contains: list):
    pass

@arg_rules(type_=str, max_length=15, contains=['05', '@'])
def create_slogan(name: str) -> str:
    return f"{name} drinks pepsi in his brand new BMW!"

assert create_slogan('johndoe05@gmail.com') is False
assert create_slogan('S@SH05') == 'S@SH05 drinks pepsi in his brand new BMW!'
Then use arg_rules on one of your functions from Lesson 8 that takes a string, for example is_palindrome,
with rules that make sense for it.
At the top of the file, add a comment: what happens with create_slogan(12345) if your decorator checks
the length before the type, and why the order of the checks matters.
"""
import functools

def arg_rules(type_: type, max_length: int, contains: list):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for sl_name in args:
                if (type(sl_name) is type_
                        and len(sl_name) <= max_length
                        and any(item in sl_name for item in contains)):
                    return func(*args, **kwargs)
                return False
        return wrapper
    return decorator

@arg_rules(type_=str, max_length=15, contains=['05', '@'])
def create_slogan(name: str) -> str:
    return f"{name} drinks pepsi in his brand new BMW!"

assert create_slogan('johndoe05@gmail.com') is False
assert create_slogan('S@SH05') == 'S@SH05 drinks pepsi in his brand new BMW!'

print(create_slogan('johndoe05@gmail.com'))
print(create_slogan('S@SH05'))
print(create_slogan(12345)) #will be error because int doesn't have len()
