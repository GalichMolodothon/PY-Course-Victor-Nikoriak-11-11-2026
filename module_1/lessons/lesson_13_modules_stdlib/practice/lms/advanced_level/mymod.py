def count_lines(lines):
    return len(lines)

def count_chars(lines):
    return sum(len(word) for word in lines)


def test(lines):
    print(f"Number of lines: {count_lines(lines)}")
    print(f"Number of chars: {count_chars(lines)}")

"""
If not use __name__ == "__main__" the result of this test call will be available in the import_file.py during import
"""
if __name__ == "__main__":
    lines = ['Lorem', 'Ipsum', 'is', 'simply', 'dummy', 'text', 'of', 'the', 'printing', 'and', 'typesetting', 'industry']
    test(lines)