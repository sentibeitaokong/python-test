import json
from enum import StrEnum


class TaskStatus(StrEnum):
    PENDING = "pending"
    DONE = "done"


if TaskStatus.PENDING == "pending":
    text = json.dumps(TaskStatus.PENDING)
    print(text)
