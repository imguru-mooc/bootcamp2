"""예제 7-A: 노트북이 찍어 주는 글자를 가공하지 않고 그대로 본다."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sysinfo import collect   # noqa: E402

for key, value in collect().items():
    print(f"[{key}]")
    print(value)
    print()
