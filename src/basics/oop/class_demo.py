# from collections import defaultdict
# class RateLimiter:
#     def __init__(self,max_calls:int):
#         self.count:dict[str,int]=defaultdict(int)
#         self.max_calls=max_calls
#     def __call__(self, user_id: str)->bool:
#         if self.count[user_id] >= self.max_calls:
#             return False
#         self.count[user_id]+=1
#         return True
# limiter=RateLimiter(max_calls=3)
# print(limiter("u1"))  # True  (第 1 次)
# print(limiter("u1"))  # True  (第 2 次)
# print(limiter("u1"))  # True  (第 3 次)
# print(limiter("u1"))  # False (超过 3 次)
# print(limiter("u2"))  # True  (u2 独立计数，第 1 次)
# print(limiter("u2"))  # True  (u2 独立计数，第 1 次)


class ConversationMemory:
    def __init__(self, max_message: int = 10):
        self.message: list[dict[str, str]] = []
        self.max_message = max_message

    def add(self, role: str, content: str):
        self.message.append({"role": role, "content": content})
        while len(self.message) > self.max_message:
            idx = next(
                (i for i, m in enumerate(self.message) if m["role"] != "system"),
                None,
            )
            if idx is None:
                # 兜底：如果全是 system 消息，找不到可丢弃项，跳出防止死循环
                break
            self.message.pop(idx)

    def __len__(self):
        return len(self.message)


memory = ConversationMemory()
memory.add("mary", "你好1")
memory.add("mary", "你好2")
memory.add("system", "你好3")
memory.add("mary", "你好4")
memory.add("mary", "你好5")
memory.add("mary", "你好6")
memory.add("system", "你好7")
memory.add("mary", "你好8")
memory.add("mary", "你好9")
memory.add("mary", "你好10")
memory.add("mary", "你好11")
memory.add("mary", "你好12")
memory.add("mary", "你好13")
memory.add("mary", "你好14")

print(memory.message)
print(len(memory))
