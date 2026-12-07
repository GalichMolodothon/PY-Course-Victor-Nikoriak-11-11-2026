import sys

import mymod

"""
yes, the folder with mymod.py will be in the sys.path list, because python search for the module mymod during the import
and if we use incorrect folder or import configuration we will get error that python couldn't find the module
"""
for i, path in enumerate(sys.path[:10], 1):
    print(f"  {i}. {path or '(поточна папка)'}")

lines = ['It', 'is', 'a', 'long', 'established', 'fact', 'that', 'a', 'reader', 'will', 'be', 'distracted',
         'by', 'the', 'readable', 'content', 'of', 'a', 'page', 'when', 'looking', 'at', 'its', 'layout']
mymod.test(lines)