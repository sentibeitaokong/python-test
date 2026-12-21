from collections import defaultdict
class RateLimiter:
    def __init__(self,max_calls:int):
        self.count:dict[str,int]=defaultdict(int)
        self.max_calls=max_calls
    def __call__(self, user_id: str)->bool:
        if self.count[user_id] >= self.max_calls:
            return False
        self.count[user_id]+=1
        return True
limiter=RateLimiter(max_calls=3)
print(limiter("u1"))  # True  (第 1 次)
print(limiter("u1"))  # True  (第 2 次)
print(limiter("u1"))  # True  (第 3 次)
print(limiter("u1"))  # False (超过 3 次)
print(limiter("u2"))  # True  (u2 独立计数，第 1 次)
print(limiter("u2"))  # True  (u2 独立计数，第 1 次)
