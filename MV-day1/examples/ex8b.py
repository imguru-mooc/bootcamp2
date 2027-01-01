"""예제 8-B [도전]: 20초 동안 1초마다 메모리 사용률을 재어 mem.log 에 쌓고 최댓값을 알려 준다."""
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from jacommon import load    # noqa: E402
from sysinfo import read     # noqa: E402

t = load("todo8")
values = []
with open(ROOT / "mem.log", "w", encoding="utf-8") as f:
    for i in range(20):
        p = t.memory_percent(read("/proc/meminfo"))
        values.append(p)
        line = f"{time.strftime('%H:%M:%S')} {p}%"
        print(line)
        f.write(line + "\n")
        time.sleep(1)
print(f"최댓값 {max(values)}% · 저장: mem.log")
