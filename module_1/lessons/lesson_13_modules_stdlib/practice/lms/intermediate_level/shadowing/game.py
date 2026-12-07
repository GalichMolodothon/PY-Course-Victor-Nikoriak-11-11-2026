import random

print(random.randint(1, 6))
"""
this is my random
Traceback (most recent call last):
  File "/beetroot/module_1/lessons/lesson_13_modules_stdlib/practice/lms/intermediate_level/shadowing/game.py", line 3, in <module>
    print(random.randint(1, 6))
AttributeError: module 'random' has no attribute 'randint'

after rename file random.py that has the same name as module random we will get 2, 4, 3 (the random.randint work as expected)

"""
