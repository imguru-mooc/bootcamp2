"""점검 8 — 과제 (exercises/todo8.py).  심화: python3 checks/check8.py   도전 포함: python3 checks/check8.py --mem"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from jacommon import Checker, load   # noqa: E402

t = load("todo8")
HEAD = "| 항목 | 필요 | 내 노트북 | 판정 |\n| --- | --- | --- | --- |\n"
MEM = "MemTotal:       16000000 kB\nMemFree:         2000000 kB\nMemAvailable:   12000000 kB\nBuffers:          300000 kB"

c = Checker("점검 8 — 과제")
c.eq("[심화] check_table — 예시와 같은 다섯 줄",
     lambda: t.check_table({"메모리 GB": 15, "남은 디스크 GB": 12}, {"메모리 GB": 8, "남은 디스크 GB": 20, "코어": 4}),
     HEAD + "| 메모리 GB | 8 | 15 | OK |\n| 남은 디스크 GB | 20 | 12 | 부족 |\n| 코어 | 4 | - | 확인 필요 |\n")
c.eq("[심화] check_table — 값이 똑같으면 OK", lambda: t.check_table({"코어": 4}, {"코어": 4}), HEAD + "| 코어 | 4 | 4 | OK |\n")
c.eq("[심화] check_table — need 가 비면 머리 두 줄만", lambda: t.check_table({"코어": 4}, {}), HEAD)
if "--mem" in sys.argv:
    c.eq("[도전] memory_percent → 25.0", lambda: t.memory_percent(MEM), 25.0)
    c.eq("[도전] memory_percent — 소수 첫째 자리", lambda: t.memory_percent("MemTotal: 3 kB\nMemAvailable: 1 kB"), 66.7)
    c.eq("[도전] memory_percent — 모양이 다르면 None", lambda: t.memory_percent("hello"), None)
c.done()
