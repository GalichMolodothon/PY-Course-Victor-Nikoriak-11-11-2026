class Dog:
    age_factor = 7

    def __init__(self, age: int | float):
        self.age = age

    def validate(self, age: int | float) -> None:
        if type(age) not in [int, float] or age < 0:
            raise TypeError('Invalid age type, expected positive int or float')

    @property
    def human_age(self) -> float | int:
        return self.age * Dog.age_factor

    @property
    def age(self) -> int | float:
        return self._age

    @age.setter
    def age(self, age: int | float) -> None:
        self.validate(age)
        self._age = age


if __name__ == "__main__":
    d = Dog(3)
    print(d.human_age)# 21
    print(d.age)# 3
    print(d.__dict__)# {'_age': 3}

    d.age = 2.5
    print(d.human_age)# 17.5

    try:
        Dog("three")
    except TypeError as e:
        print(e)#Invalid age type, expected positive int or float

    try:
        Dog(-6)
    except TypeError as e:
        print(e)#Invalid age type, expected positive int or float

    try:
        d.human_age = 5
    except AttributeError as e:
        print(e)# can't set attribute 'human_age'

