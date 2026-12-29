import logging
import tempfile
from pathlib import Path

logging.basicConfig(level=logging.DEBUG, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)


def extract_h1_title(md_path: Path) -> str:
    try:
        with md_path.open("r", encoding="utf-8") as f:
            first_line = f.readline().strip()
    except FileNotFoundError as e:
        logger.warning("文件找不到 %s", e)
        return md_path.stem
    if first_line.startswith("# "):
        title = first_line[2:].strip()
        if title:
            return title
    logger.warning("首行找不到一级标题:%s,使用文件名:%s兜底", md_path, md_path.stem)
    return md_path.stem


with tempfile.TemporaryDirectory() as tmp:
    base = Path(tmp)

    # 1. 正常有一级标题
    f1 = base / "guide.md"
    f1.write_text("# Python 实战指南\n正文内容...", encoding="utf-8")
    assert extract_h1_title(f1) == "Python 实战指南"

    # 2. 第一行是二级标题（没有一级标题）-> 兜底返回 stem + warning
    f2 = base / "notes.md"
    f2.write_text("## 这是二级标题\n正文...", encoding="utf-8")
    assert extract_h1_title(f2) == "notes"

    # 3. 文件不存在 -> 兜底返回 stem + warning
    f3 = base / "missing_doc.md"
    assert extract_h1_title(f3) == "missing_doc"
