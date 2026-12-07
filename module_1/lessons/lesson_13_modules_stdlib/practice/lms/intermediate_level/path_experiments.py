import sys

import prices
print("Imported successfully:", prices)
"""
Imported successfully: <module 'prices' from '/beetroot/module_1/lessons/lesson_13_modules_stdlib/practice/lms/intermediate_level/prices.py'>
"""

# from ..prices_inside import test
"""
Traceback (most recent call last):
  File "/beetroot/module_1/lessons/lesson_13_modules_stdlib/practice/lms/intermediate_level/path_experiments.py", line 4, in <module>
    from ..prices_inside import test
ImportError: attempted relative import with no known parent package
"""


sys.path.append("/mnt/5b305b29-02d5-49f5-b913-50d253988409/python_test/beetroot/module_1/lessons/lesson_13_modules_stdlib/practice/lms")
import prices_outside
print("Imported successfully:", prices_outside)
"""
Imported successfully: <module 'prices_outside' from '/beetroot/module_1/lessons/lesson_13_modules_stdlib/practice/lms/prices_outside.py'>
  1. /beetroot/module_1/lessons/lesson_13_modules_stdlib/practice/lms/intermediate_level
  2. /usr/lib/python310.zip
  3. /usr/lib/python3.10
  4. /usr/lib/python3.10/lib-dynload
  5. /beetroot/.venv/lib/python3.10/site-packages
  6. /beetroot/module_1/lessons/lesson_13_modules_stdlib/practice/lms
"""


for i, path in enumerate(sys.path[:10], 1):
    print(f"  {i}. {path or '(поточна папка)'}")

"""
There is logic of importing modules, where Python searches for modules according to priority.
  1. /beetroot/module_1/lessons/lesson_13_modules_stdlib/practice/lms/intermediate_level 
  2. /beetroot
  3. /beetroot/module_4/lessons/lesson_46_websocket_chat/crispy_notes_project
  4. /beetroot/module_1/lessons/lesson_13_modules_stdlib/project
  ...
"""