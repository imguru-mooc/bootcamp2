"""점검 7 — 빈칸 채우기 7 · 직접 구현 7."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from jacommon import Checker, load   # noqa: E402

b = load("blank7")
t = load("todo7")
FREE = ("               total        used        free      shared  buff/cache   available\n"
        "Mem:           15731        3120        9012         410        3599       11876\n"
        "Swap:           2047           0        2047")

c = Checker("점검 7 — 노트북 정보 읽기")
c.eq("빈칸 ①② parse_version → '22.04'", lambda: b.parse_version("Ubuntu 22.04.5 LTS"), "22.04")
c.eq("빈칸 ①  숫자가 없으면 'unknown'", lambda: b.parse_version("hello"), "unknown")
c.eq("빈칸 ③  parse_memory → 15731", lambda: b.parse_memory(FREE), 15731)
c.eq("빈칸 ④  parse_disk → 73", lambda: b.parse_disk("/dev/nvme0n1p5      98G   21G   73G  23% /"), 73)
c.eq("직접 구현 info_table — 네 줄 표",
     lambda: t.info_table({"OS": "Ubuntu 22.04", "메모리": "15731 MB"}),
     "| 항목 | 값 |\n| --- | --- |\n| OS | Ubuntu 22.04 |\n| 메모리 | 15731 MB |\n")
c.eq("직접 구현 info_table — 빈 dict 는 머리 두 줄만", lambda: t.info_table({}), "| 항목 | 값 |\n| --- | --- |\n")
c.done()
