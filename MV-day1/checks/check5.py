"""점검 5 — 터미널 미션: ~/work/MV-day1/practice 폴더를 다섯 가지로 정리했는가."""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from jacommon import ROOT, Checker   # noqa: E402

P = ROOT / "practice"
if not P.exists():
    print("❌ practice 폴더가 없습니다 — 먼저  cp -r data/mess practice"); sys.exit(1)


def names(folder, pattern):
    return sorted(p.name for p in (P / folder).glob(pattern))


def number(path):
    return int(path.read_text().split()[0])


c = Checker("점검 5 — 터미널 미션")
c.eq("T1 logs 폴더에 .log 세 개", lambda: (names("logs", "*.log"), names(".", "*.log")), (["backup.log", "camera.log", "login.log"], []))
c.eq("T2 images 폴더에 사진 네 장", lambda: (names("images", "*.jpg"), names(".", "*.jpg")), ([f"photo_{i}.jpg" for i in range(1, 5)], []))
c.eq("T3 junk.tmp 를 지웠다", lambda: (P / "junk.tmp").exists(), False)
c.eq("T4 run.sh 에 실행 권한이 있다", lambda: os.access(P / "run.sh", os.X_OK), True)
c.eq("T5 error_count.txt 에 camera.log 의 ERROR 줄 수",
     lambda: number(P / "error_count.txt"), sum("ERROR" in ln for ln in (ROOT / "data/mess/camera.log").read_text().splitlines()))
c.eq("원본 data/mess 는 그대로 있다", lambda: len(list((ROOT / "data/mess").iterdir())), 9)
c.done()
