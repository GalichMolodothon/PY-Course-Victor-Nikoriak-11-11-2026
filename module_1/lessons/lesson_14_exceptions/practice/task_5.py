"""
Task 5 — A silent bug. This function should return 6 for [1, 2, 3], but returns something else:

def total_of(numbers):
    total = 0
    for n in numbers:
        try:
            total += nubmer
        except:
            pass
    return total
Run it and find out why it returns that result. Since no error message is shown, make Python display it.
Fix the function, then change the error handling so a similar bug cannot go unnoticed. Explain your choice in one comment.

AI-resistant part: copy the actual error message verbatim into a comment after making Python show it.
Explain in one sentence what would happen if the function processed ten thousand records.
"""
def total_of(numbers):
    total = 0
    for n in numbers:
        try:
            total += nubmer
            # total += n
        except:
            pass
            # raise NameError(f"Check variable naming")#logic, source of the error it's variable name
    return total

try:
    print(total_of([1, 2, 3]))
except NameError as e:
    print(f"{type(e).__name__}: {e}") #NameError: name 'nubmer' is not defined

"""
AI-resistant part: copy the actual error message verbatim into a comment after making Python show it.
Explain in one sentence what would happen if the function processed ten thousand records.
Answer:
We get incorrect value as result because our total calculation doesnt' work and doesn't sum list values
"""