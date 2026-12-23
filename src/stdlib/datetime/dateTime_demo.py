from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import tempfile

# 1. 生成带 UTC 时区的当前时间 & 7 天后的过期时间
# 推荐 datetime.now(timezone.utc)，不要用已废弃且不带时区的 datetime.utcnow()
now = datetime.now(timezone.utc)
expires_at = now + timedelta(days=7)

payload = {
    "created_at": now.isoformat(),
    "expires_at": expires_at.isoformat(),
}

with tempfile.TemporaryDirectory() as tmp:
    json_path = Path(tmp) / "token.json"

    # 2. 写入 JSON 文件
    json_text = json.dumps(payload, indent=2, ensure_ascii=False)
    json_path.write_text(json_text, encoding="utf-8")
    print("写入的 JSON:\n" + json_text)

    # 3. 读出 JSON 并还原为带时区的 datetime 对象
    loaded = json.loads(json_path.read_text(encoding="utf-8"))
    restored_now = datetime.fromisoformat(loaded["created_at"])
    restored_expires = datetime.fromisoformat(loaded["expires_at"])
print("\n还原成功:", repr(restored_now))
print("过期时间:", repr(restored_expires))
