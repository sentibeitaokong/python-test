from typing import Protocol, runtime_checkable


@runtime_checkable
class Storage(Protocol):
    def save(self, key: str, val: str): ...

    def get(self, key: str) -> str | None: ...


class MemoryStorage:
    def __init__(self):
        self.data: dict[str, str] = {}

    def save(self, key: str, val: str):
        self.data[key] = val

    def get(self, key: str) -> str | None:
        return self.data.get(key)


def handle(store: Storage) -> None:
    store.save("user", "Alice")
    print("读取user", store.get("user"))


mem = MemoryStorage()
assert isinstance(mem, Storage)
print(handle(MemoryStorage()))
