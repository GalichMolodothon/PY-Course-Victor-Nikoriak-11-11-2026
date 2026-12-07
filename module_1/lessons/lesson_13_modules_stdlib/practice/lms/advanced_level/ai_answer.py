from itertools import chain

def count_chars(words):
    return sum(1 for _ in chain.from_iterable(words))

def test(lines):
    print(f"Number of chars: {count_chars(lines)}")


lines = ['Lorem', 'Ipsum', 'is', 'simply', 'dummy', 'text', 'of', 'the', 'printing', 'and', 'typesetting', 'industry']
print(count_chars(lines))
"""
itertools.chain(*iterables)
Make an iterator that returns elements from the first iterable until it is exhausted, then proceeds to the next iterable,
until all of the iterables are exhausted. This combines multiple data sources into a single iterator.
Roughly equivalent to:

Copy
def chain(*iterables):
    # chain('ABC', 'DEF') → A B C D E F
    for iterable in iterables:
        yield from iterable

Note that unpacking in comprehensions provides similar functionality so that list(chain(p, q)) could be written as [*s for s in (p, q)].
"""