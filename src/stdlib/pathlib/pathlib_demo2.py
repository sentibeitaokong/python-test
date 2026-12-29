import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    (root / "notes").mkdir()
    (root / "1.txt").write_text("aaa", encoding="utf-8")
    (root / "2.txt").write_text("bbbbbbbbb", encoding="utf-8")
    (root / "notes" / "1.md").write_text("ccccc", encoding="utf-8")
    (root / "2.md").write_text("dddddd", encoding="utf-8")
    nums: list[tuple[str, int]] = []
    for file in root.rglob("*.md"):
        nums.append((str(file.relative_to(root)), file.stat().st_size))
    print(list(sorted(nums, key=lambda s: s[1], reverse=True)))
