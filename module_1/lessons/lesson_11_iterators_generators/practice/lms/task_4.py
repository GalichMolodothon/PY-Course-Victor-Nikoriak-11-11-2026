"""
Task 4 — Your own code, lazy

Take a function from lesson 8 (P1) that builds and returns a list — for example, FizzBuzz values or all palindromes
 in a range. Write a generator version next to the original.

- Print the first 10 values of the generator using a for loop, a counter and break.
Do not turn the whole generator into a list.
- Compare the size of the list and the generator for a large n using sys.getsizeof(). Record both numbers in a comment.
- At the top of the file, explain in a comment when the list version is still better for your task, and why.
AI-resistant part: use your own function from lesson 8. Your explanation in step 3 must refer to that function and how you use its results.
"""
import sys

def fizzbuzz(n):
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result

def fizzbuzz_generator(n):
    for i in range(1, n + 1):
        if i % 15 == 0:
            yield "FizzBuzz"
        elif i % 3 == 0:
            yield "Fizz"
        elif i % 5 == 0:
            yield "Buzz"
        else:
            yield str(i)

print('===origin===')
print(f"{fizzbuzz(15)=}")
print(f"{sys.getsizeof(fizzbuzz(15))=}")
print('===generator===')
print(f"{fizzbuzz_generator(15)}")
print(f"{sys.getsizeof(fizzbuzz_generator(15))=}")
print(f"{list(fizzbuzz_generator(15))=}")
count = 0
for value in fizzbuzz_generator(15):
    print(value)
    count += 1
    if count == 10:
        break
