"""
Task 2. Logger Write a decorator that prints a function with arguments passed to it.
NOTE! It should print the function, not the result of its execution!

For example: "add called with 4, 5" "test_some2 called with 2, b='y', c='e'"

def logger(func):
    pass

@logger
def add(x, y):
    return x + y

@logger
def square_all(*args):
    return [arg ** 2 for arg in args]

@logger
def test_some2(a, b, c):
    return a
Before running, write as comments what print(add(4, 5)) shows – there will be two lines.
Then print add.__name__ without functools.wraps and with it, and write both results in a comment.
"""
import functools

def logger(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("виклик функції", func.__name__, args)
        return func(*args, **kwargs)
    return wrapper

@logger
def add(x, y):
    return x + y

@logger
def square_all(*args):
    return [arg ** 2 for arg in args]

@logger
def test_some2(a, b, c):
    return a

print(add(4, 5)) #виклик, add, (4,5) and return sum(x, y) for current print
print(add.__name__)
print(square_all(4, 5))
print(test_some2(4, 5, 5))