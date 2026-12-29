import functools


@functools.lru_cache
def load_settings() -> dict[str:str]:
    print("正在读取 .env...")
    return {"name": "Alick"}


load_settings()
load_settings()
load_settings()
load_settings()
load_settings()
