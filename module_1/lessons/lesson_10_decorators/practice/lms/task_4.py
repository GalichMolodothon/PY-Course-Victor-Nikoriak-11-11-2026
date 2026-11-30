"""
Write a decorator that takes a list of stop words and replaces them with * in the string that the decorated function returns

def stop_words(words: list):
    pass

@stop_words(['pepsi', 'BMW'])
def create_slogan(name: str) -> str:
    return f"{name} drinks pepsi in his brand new BMW!"

assert create_slogan("Steve") == "Steve drinks * in his brand new *!"
Before running, write as comments what create_slogan("BMW") and create_slogan("Pepsi") return.
"""
import functools

def stop_words(words: list):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            text = func(*args, **kwargs)
            for word in words:
                text = text.replace(word, "*")
            return text
        return wrapper
    return decorator

@stop_words(['pepsi', 'BMW'])
def create_slogan(name: str) -> str:
    return f"{name} drinks pepsi in his brand new BMW!"

@stop_words(['pepsi'])
def create_slogan_1(name: str) -> str:
    return f"{name} drinks pepsi in his brand new BMW!"

@stop_words(['BMW'])
def create_slogan_2(name: str) -> str:
    return f"{name} drinks pepsi in his brand new BMW!"

assert create_slogan("Steve") == "Steve drinks * in his brand new *!"
print(create_slogan("Steve"))
print(create_slogan_1("Steve"))
print(create_slogan_2("Steve"))


