import random

"""
чистая
"""
def f1(x):
    return x * 2


"""
не чистая, изменяет data
"""
def f2(data):
    # data.sort()
    # return data
    return sorted(data)


"""
чистая, возвращает новую строку
"""
def f3(text):
    return text.strip().lower()


"""
не чистая, случайное число
"""
def f4():
    return random.random()


def f4_pure(seed):
    rng = random.Random(seed)
    return rng.random()


"""
не чистая, print
"""
def f5(a, b):
    print(a)
    print(type(a), type(b))
    return a + b


"""
чистая, возвращает новый лист
"""
def f6(items, new_item):
    print(items)
    return items + [new_item]


def run_pipeline(data: str, pipeline: list, on_step=None) -> str:
    result = data
    for step in pipeline:
        result = step(result)
        if on_step is not None:
            on_step(step, result)
    return result


def log_step(step, result):
    name = getattr(step, "__name__", repr(step))
    print(f"Step {name} -> {result}")

if __name__ == "__main__":
    steps = [
        f1,
        f2,
        lambda data: f3(str(data)),
        lambda data: f5(data.rstrip(']'), ', 100') + ']',
        lambda data: f6(data.lstrip('[').rstrip(']').split(','), 5)
    ]

    output = run_pipeline([3, 1, 4], steps, on_step=log_step)
    print("Result:", output)
