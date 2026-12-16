from collections.abc import Callable


def process_number(n: int, callback: Callable[[int], None]) -> None:
    return callback(n)


def print_result(result: int) -> None:
    print(result)


def square_result(result: int) -> None:
    return result ** 2


def cube_result(result: int) -> None:
    return result ** 3

if __name__ == "__main__":
    print(f"process_number(2, print_result) -> ")
    process_number(2, print_result)
    print(f"process_number(3, square_result) -> {process_number(3, square_result)}")
    print(f"process_number(4, cube_result) -> {process_number(4, cube_result)}")