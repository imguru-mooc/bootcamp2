"""예제 7-B: 빈칸 7 + 직접 구현 7 로 LAPTOP.md 를 만든다."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from jacommon import load      # noqa: E402
from sysinfo import collect    # noqa: E402

b, t = load("blank7"), load("todo7")
raw = collect()
info = {
    "OS": raw["OS"],
    "버전": b.parse_version(raw["OS"]),
    "커널": raw["커널"],
    "CPU": raw["CPU"],
    "Python": raw["Python"],
    "메모리": f"{b.parse_memory(raw['free'])} MB",
    "남은 디스크": f"{b.parse_disk(raw['df'])} GB",
}
text = "# 내 노트북\n\n" + t.info_table(info)
(ROOT / "LAPTOP.md").write_text(text, encoding="utf-8")
print(text)
print("저장: LAPTOP.md")
