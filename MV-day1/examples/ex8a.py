"""예제 8-A: 4주 과정의 조건과 내 노트북을 견주어 ENV.md (개발 환경 v0.1) 를 만든다."""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from jacommon import load      # noqa: E402
from sysinfo import collect, sh    # noqa: E402

b, t7, t8 = load("blank7"), load("todo7"), load("todo8")
NEED = {"메모리 GB": 8, "남은 디스크 GB": 20, "CPU 코어": 4}      # 수업 기준 — 부족하면 강사와 의논한다
raw = collect()
have = {"메모리 GB": round(b.parse_memory(raw["free"]) / 1024), "남은 디스크 GB": b.parse_disk(raw["df"]), "CPU 코어": os.cpu_count()}
tools = {"OS": raw["OS"], "Python": raw["Python"], "vim": sh("vim --version | head -1").split(" (")[0], "git": sh("git --version")}
try:
    import cv2
    tools["OpenCV (가상환경 ja)"] = cv2.__version__
except ImportError:
    tools["OpenCV (가상환경 ja)"] = "없음 — source ~/venv/ja/bin/activate 뒤 다시"

text = "# 개발 환경 v0.1 — 내 노트북\n\n## 도구\n\n" + t7.info_table(tools) + "\n## 4주 과정의 조건\n\n" + t8.check_table(have, NEED)
(ROOT / "ENV.md").write_text(text, encoding="utf-8")
print(text)
print("저장: ENV.md")
