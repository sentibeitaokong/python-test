from src.basics.mini_app.exceptions import NotFoundError

users: dict[int, dict[str, str]] = {
    1: {"uid": 1, "name": "Alice"},
    2: {"uid": 2, "name": "Nick"},
}


def get_user(uid: int) -> dict:
    if uid not in users:
        raise NotFoundError("uid", "没找到")
    return users[uid]
