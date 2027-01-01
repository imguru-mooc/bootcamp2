"""점검 4 — vi 미션 (exercises/vi_mission.py) 다섯 가지를 다 했는가."""
import contextlib
import io
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from jacommon import ROOT, Checker   # noqa: E402

folder = "solutions" if os.environ.get("JA_SOL") == "1" else "exercises"
text = (ROOT / folder / "vi_mission.py").read_text(encoding="utf-8")
lines = [ln for ln in text.splitlines() if ln.strip()]


def run_output():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(text, "vi_mission.py", "exec"), {})   # 문법이 틀리면 여기서 오류
    return buf.getvalue().strip()


c = Checker("점검 4 — vi 미션")
c.eq("M1 DELETE_ME 줄을 지웠다", lambda: any("DELETE_ME" in ln for ln in lines if not ln.startswith("# M")), False)   # 머리말의 설명 줄은 세지 않는다
c.eq("M2 colour → color (남은 colour 0개)", lambda: text.count("colour"), 0)
c.eq("M3 label 줄의 주석을 풀었다", lambda: any(ln.startswith("    label = names.get(") for ln in lines), True)
c.eq("M4 return 줄이 4칸 들여쓰기", lambda: any(ln.startswith("    return f") for ln in lines), True)
c.eq("M5 마지막 줄이 print(describe(\"red\"))", lambda: lines[-1].strip(), 'print(describe("red"))')
c.eq("실행 결과가 'red = 빨강'", run_output, "red = 빨강")
c.done()
