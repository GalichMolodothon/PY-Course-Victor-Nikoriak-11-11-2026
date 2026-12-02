"""
Create your own implementation of the built-in function enumerate, named with_index.

The function takes two parameters:

iterable — the iterable to process;
start — the starting index, with a default value of 0.
Write it as a generator function with yield.

Tip: see the documentation for the enumerate function.

AI-resistant part: before running the code, write comments predicting what print(with_index("abc", 1))
and print(list(with_index("abc", 1))) show. Explain in one sentence why the outputs differ.
"""

def with_index(iterable, start=0):
    for el in iterable:
        yield start, el
        start += 1

print(with_index("abc", 1)) #only create generator and return generator object
print(list(with_index("abc", 1)))# list run generator and append returned values
print(list(with_index("abc", 4)))