import functools
import time
from collections.abc import Callable


def retry(max_attempts: int = 3, delay: float = 0.5):
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempts in range(1, max_attempts + 1):
                try:
                    func(*args, **kwargs)
                except Exception:
                    if attempts == max_attempts:
                        raise
                    time.sleep(delay)

        return wrapper

    return decorator


@retry(2, 1)
def unstable():
    print("再尝试一次")
    raise ValueError("失败")


unstable()
