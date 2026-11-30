"""
Task 1. A function inside a function Write a Python program to access a function inside a function
(Tips: use function, which returns another function). Before running, write as comments what each of these lines prints:
print(get_greeter()) and print(get_greeter()("Olena")), where get_greeter is your outer function.
 Explain in one sentence why the results differ.
"""

def get_greeter():
    def greet(name):
        return f"Hello, {name}!"
    return greet

print(get_greeter()) #print data about function because function get_greeter() return function greet(name)
print(get_greeter()("Olena")) #print "Hello, Olena!" because get_greeter() return function and second call to greet(name)
# with "Olena" that return string with text and name.
