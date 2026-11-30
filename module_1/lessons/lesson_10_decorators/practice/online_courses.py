import functools

def deny_role(*blocked_roles):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            if current_user["role"] in blocked_roles:
                print("Доступ заборонено:", func.__name__)
                return
            return func(*args, **kwargs)
        return wrapper
    return decorator

@deny_role("guest")
def open_homework(number):
    # print("Домашнє завдання " + str(number))
    return "Домашнє завдання " + str(number)

@deny_role("guest", "student")
def check_homework(number):
    return "Домашнє завдання перевіряє " + current_user["name"]

users = [
    {"name": "Гість", "role": "guest"},
    {"name": "Марко", "role": "student"},
    {"name": "Оля", "role": "mentor"},
]
for user in users:
    current_user = user
    print("---", user["name"], "---")
    print(check_homework(3))
    print(open_homework(3))
    print(open_homework(number=4))

