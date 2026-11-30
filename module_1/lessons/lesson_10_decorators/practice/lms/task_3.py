"""
Task 3. A factory of math operations
Write a Python function called operation_mapper, which takes a math operation as a string: "+", "-", "/", "*", "**".
It should return a function that takes two parameters, applies the operation to them and returns the result.
Only these five operations are passed.

def _add(a, b):
    pass

def operation_mapper(operation):
    pass

print(operation_mapper("+")(1, 2))  # prints 3
Before running, write as comments what operation_mapper("/")(7, 2) and operation_mapper("**")(2, 10) return.
Then answer in a comment: is operation_mapper a decorator? Why or why not?
"""
def _add(a, b):
    return a + b

def _subtract(a, b):
    return a - b

def _multiply(a, b):
    return a * b

def _divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Деление на ноль")
    return a / b  # всегда возвращает float

def _power(a, b):
    return a ** b

def incorrect_operation(*arg):
    return f"Not a valid operation"

#it's not a decorator it more like factory function
def operation_mapper(operation):
    match operation:
        case "+":
            return _add
        case "-":
            return _subtract
        case "/":
            return _divide
        case "*":
            return _multiply
        case "**":
            return _power
        case _:
            return incorrect_operation

print(f"{operation_mapper('+')(1, 2) = }")  # prints 3
print(f"{operation_mapper('-')(7, 2) = }")
print(f"{operation_mapper('+')(7, 2) = }")
print(f"{operation_mapper('/')(3, 5) = }")
print(f"{operation_mapper('**')(2, 10) = }")
print(f"{operation_mapper('**а')(2, 10) = }")