def create_user(username: str, *,
                role: str = "member",
                tags: list[str] | None = None,
                **extra) -> dict:

    return {
        "username":username,
        "role":role,
        "tags":[] if tags is None else list(tags),
        **extra}

try:
    create_user('Alice','admin')
    assert False,'不允许出现位置参数'
except TypeError:
    pass

u1=create_user('Alice')
u2=create_user('Bob')
u1['tags'].append('vip')
assert u1['tags'] == ['vip']
assert u2['tags'] == []
assert u1['tags'] is not u2['tags']

u3=create_user('nick',role='admin',tags=['dev'],email='12312312@qq.com',flag=True)

assert u3 == {
    'username':'nick',
    'role':'admin',
    'tags':['dev'],
    'email':'12312312@qq.com',
    'flag':True
}
print('所有验证都通过')
