import functools
from collections.abc import Callable

ROUTES: dict[tuple[str, str], Callable] = {}


def route(method: str, path: str):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            print(f"[LOG]{method.upper()}{path}|func={func.__name__}")
            return func(*args, **kwargs)

        ROUTES[(method.upper(), path)] = wrapper
        return wrapper

    return decorator


@route("GET", "/hello")
def hello():
    return {"msg": "world"}


@route("POST", "/users")
def user():
    return {"user": "xunbei"}


# 验证：模拟框架分发请求
print(ROUTES[("GET", "/hello")]())
print(ROUTES[("POST", "/users")]())
assert hello.__name__ == "hello"
assert user.__name__ == "user"
