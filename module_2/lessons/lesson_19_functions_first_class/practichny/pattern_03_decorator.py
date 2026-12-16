from collections.abc import Callable
import functools
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")

current_role = {"role": "admin"}

def requires_role(role: str) -> Callable[[Callable[P, R]], Callable[P, R]]:
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            if current_role["role"] != role:
                print(f"Доступ для {current_role['role']} заборонено:", func.__name__)
                return
            return func(*args, **kwargs)
        return wrapper
    return decorator

@requires_role("admin")
def delete_user():
    print("Видалено!")

@requires_role("moderator")
def hide_comment():
    print("Сховано!")

if __name__ == "__main__":
    test_users = [
        {"role": "admin"},
        {"role": "moderator"},
        {"role": "gues"}
    ]
    for user in test_users:
        current_role = user
        print("---", user["role"], "---")
        delete_user()
        hide_comment()
