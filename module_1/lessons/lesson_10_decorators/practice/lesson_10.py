
import functools

views = {}

def require_role(*allowed_roles):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            if current_user["role"] not in allowed_roles:
                print("Доступ заборонено:", func.__name__)
                return
            return func(*args, **kwargs)
        return wrapper
    return decorator

def count_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        views[func.__name__] = views.get(func.__name__, 0) + 1
        return func(*args, **kwargs)
    return wrapper

@count_calls
@require_role("guest", "user", "moderator", "admin")
def view_post(post_id):
    print(current_user["name"], "переглядає пост", post_id)

@count_calls
@require_role("user", "admin")
def create_post(title):
    print(current_user["name"], "створює пост:", title)

@count_calls
@require_role("user", "moderator", "admin")
def edit_post(post_id):
    print(current_user["name"], "редагує пост", post_id)

@count_calls
@require_role("moderator", "admin")
def publish_post(post_id):
    print(current_user["name"], "публікує пост", post_id)

@count_calls
@require_role("admin")
def delete_post(post_id):
    print(current_user["name"], "видаляє пост", post_id)

@count_calls
@require_role("admin")
def archive_post(post_id):
    print(current_user["name"], "архівує пост", post_id)


users = [
    {"name": "Іван", "role": "guest"},
    {"name": "Марко", "role": "moderator"},
    {"name": "Оля", "role": "admin"},
]
for user in users:
    current_user = user
    print("---", user["name"], "---")
    view_post(1)
    edit_post(1)
    publish_post(1)
    delete_post(1)
print(views)
# import functools
#
# current_user = {"name": "Іван", "role": "guest"}
#
# def require_admin(func):
#     @functools.wraps(func)
#     def wrapper(*args, **kwargs):
#         if current_user["role"] != "admin":
#             print("Доступ заборонено")
#             return
#         return func(*args, **kwargs)
#     return wrapper
#
# def log_call(func):
#     @functools.wraps(func)
#     def wrapper(*args, **kwargs):
#         print("виклик", func.__name__, args)
#         return func(*args, **kwargs)
#     return wrapper
#
# def require_role(*allowed_roles):
#     def decorator(func):
#         @functools.wraps(func)
#         def wrapper(*args, **kwargs):
#             if current_user["role"] not in allowed_roles:
#                 print("Доступ заборонено, потрібна роль:", " або ".join(allowed_roles))
#                 return
#             return func(*args, **kwargs)
#         return wrapper
#     return decorator
#
# def view_post(post_id):
#     if current_user["role"] not in ["guest", "user", "admin"]:
#         print("Доступ заборонено")
#         return
#     print(current_user["name"], "переглядає пост", post_id)
#
#
# def create_post(title):
#     if current_user["role"] not in ["user", "admin"]:
#         print("Доступ заборонено")
#         return
#     print(current_user["name"], "створює пост:", title)
#
# # def delete_post(post_id):
# #     print(current_user["name"], "видаляє пост", post_id)
#
# @log_call
# @require_role("admin")
# def delete_post(post_id):
#     print(current_user["name"], "видаляє пост", post_id)
#
# @require_admin
# def archive_post(post_id):
#     print(current_user["name"], "архівує пост", post_id)
#
# @log_call
# @require_admin
# def rename_post(post_id, title):
#     """Змінює назву поста."""
#     print("Пост", post_id, "тепер називається", title)
#
# @require_role("user", "admin")
# def create_post(title):
#     print(current_user["name"], "створює пост:", title)
#
# current_user = {"name": "Іван", "role": "guest"}
# delete_post(9)
#
# # current_user = {"name": "Іван", "role": "guest"}
# # create_post("Привіт")
# # current_user = {"name": "Марта", "role": "user"}
# # create_post("Привіт")
# # view_post(1)
# # create_post("Мій перший пост")
# # delete_post(1)
# #
# # current_user = {"name": "Оля", "role": "admin"}
# # delete_post(1)
# # delete_post = require_admin(delete_post)
# #
# # current_user = {"name": "Іван", "role": "guest"}
# # delete_post(7)
# # current_user = {"name": "Оля", "role": "admin"}
# # delete_post(7)
# # archive_post(3)
# rename_post(3, "Нова назва")
# # print(rename_post.__name__)
# # print(rename_post.__doc__)
