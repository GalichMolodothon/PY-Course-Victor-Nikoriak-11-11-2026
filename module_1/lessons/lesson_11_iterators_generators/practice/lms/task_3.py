"""
This code should print the squares of the even numbers from 0 to 9, followed by the maximum and the sum of the squares from 0 to 4. It has two bugs.

def even_squares(numbers):
    for n in numbers:
        if n % 2 == 0:
            return n * n


evens = even_squares(range(10))
print(list(evens))

squares = (n * n for n in range(5))
print(max(squares))
print(sum(squares))
Before running the code, write comments predicting what each print should show. Run the code and record what actually happens, including whether execution reaches every print.
Fix both bugs. Keep even_squares a generator function.
Above each fix, add a comment beginning with # Bug:. Explain in your own words why the original code did not work.
"""
# def even_squares(numbers):
#     for n in numbers:
#         if n % 2 == 0:
#             return n * n

def even_squares(numbers):
    for n in numbers:
        if n % 2 == 0:
            yield n * n

evens = even_squares(range(10))
print(evens)#return only first number according to condition {if n % 2 == 0:}, print number '0'
print(list(evens))#error, because return int '0'

# squares = (n * n for n in range(5))#generator we can take only one time, max()=>ok but in sum() empty generator
squares = [n * n for n in range(5)]
print(squares)
print(max(squares))
print(sum(squares))