"""점검 3 — 노트북 환경 (Ubuntu 22.04 · 필수 도구)."""
import importlib.util
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from jacommon import Checker   # noqa: E402
from sysinfo import os_name    # noqa: E402

TOOLS = ["vim", "git", "curl", "ctags", "tree", "htop", "pip3"]

c = Checker("점검 3 — 노트북 환경")
c.eq(f"Ubuntu 22.04 인가 (지금: {os_name()})", lambda: "22.04" in os_name(), True)
c.eq(f"Python 3.10 이상인가 (지금: {sys.version.split()[0]})", lambda: sys.version_info >= (3, 10), True)
for tool in TOOLS:
    c.eq(f"{tool} 설치됨", lambda t=tool: shutil.which(t) is not None, True)
c.eq("python3-venv 설치됨 (6교시에 씀)", lambda: importlib.util.find_spec("ensurepip") is not None, True)
c.eq("자료 폴더가 ~/work/MV-day1 에 있다", lambda: Path(__file__).resolve().parents[1] == Path.home() / "work" / "MV-day1", True)
c.done()
