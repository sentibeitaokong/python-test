import copy


def append_system_prompt(messages: list[dict], prompt: str) -> list[dict]:
    system_msg = {"role": "system", "content": prompt}
    return [system_msg, *copy.deepcopy(messages)]


message = [
    {"role": "user", "content": "你好"},
    {"role": "assistant", "content": "你好！有什么可以帮你？"},
]
snapshot = copy.deepcopy(message)
newMessages = append_system_prompt(message, "你是一段python程序")
assert snapshot == message
print(newMessages)
