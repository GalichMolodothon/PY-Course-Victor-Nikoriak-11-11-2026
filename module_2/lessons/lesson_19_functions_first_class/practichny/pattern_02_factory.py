from collections.abc import Callable

def make_power(n: int) -> Callable[[int], None]:
    def exponentiation(number):
        return number ** n

    return exponentiation

if __name__ == "__main__":
    square = make_power(2)
    cube   = make_power(3)

    print(square(4))  # 16
    print(cube(3))    # 27

    # Бонус: використай make_power як callback у map
    numbers = [1, 2, 3, 4, 5]
    squares = list(map(square, numbers))
    cubes = list(map(cube, numbers))
    print(f"Square numbers: {squares}")
    print(f"Cube numbers: {cubes}")