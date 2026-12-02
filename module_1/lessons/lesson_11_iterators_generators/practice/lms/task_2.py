"""
Task 2 — in_range

Create your own implementation of the built-in function range, named in_range().

The function takes three parameters:

start — the first value;
end — the boundary, excluded from the sequence;
step — an optional step, with a default value of 1.
Write it as a generator function. Assume that step is never 0.

Tip: see the documentation for the range function.

AI-resistant part: before running the code, write comments predicting what list(in_range(10, 0, -3))
and list(in_range(5, 1)) return. Then check your answers against the built-in range.

Submission: with_index.py and in_range.py, with predictions and explanations in comments.
"""

def in_range(start, end=None, step=1):
    if step == 0:
        raise ValueError("step must be >= 0")
    if end is None:
        start, end = 0, start

    current = start
    if step > 0:
        while current < end:
            yield current
            current += step
    elif step < 0:
        while current > end:
            yield current
            current += step

print(f"{'in_range(10, 0, -3):':<20}", list(in_range(10, 0, -3)))
print(f"{'range(10, 0, -3):':<20}", list(range(10, 0, -3)))

print(f"{'in_range(5, 1):':<20}", list(in_range(5, 1)))
print(f"{'range(5, 1):':<20}", list(range(5, 1)))

try:
    print(f"{'in_range(5, 1)':<20}", list(in_range(5, 1, 0)))
except ValueError as e:
    print(f"{'in_range(5, 1):':<20} {e}")
try:
    print(f"{'range(5, 1):':<20}", list(range(5, 1, 0)))
except ValueError as e:
    print(f"{'range(5, 1):':<20} {e}")