from functools import singledispatch

@singledispatch
def render(value):
    return str(value)

@render.register
def _(value: list):
    return ', '.join(map(str, value))

@render.register
def _(value: dict):
    return ', '.join(f'{k}={v}' for k, v in value.items())

print(render(42))         # 42
print(render([1, 2, 3]))  # 1, 2, 3
print(render({'a': 1}))   # a=1
