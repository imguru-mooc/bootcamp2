"""점검 6 — 가상환경 · OpenCV · 빈칸 채우기 6.  (가상환경을 켠 터미널에서 실행합니다)"""
import importlib.util
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from jacommon import Checker, load   # noqa: E402

c = Checker("점검 6 — Python 환경과 첫 영상")
c.eq("가상환경 (ja) 이 켜져 있다", lambda: sys.prefix != sys.base_prefix, True)
c.eq("numpy · OpenCV 가 설치돼 있다", lambda: all(importlib.util.find_spec(m) for m in ("numpy", "cv2")), True)
if c.bad:
    print("   → source ~/venv/ja/bin/activate  를 먼저 실행했는지, pip install 이 끝났는지 확인하세요"); c.done()
b = load("blank6")
c.eq("빈칸 ①  blank_canvas(240, 320) 의 모양", lambda: b.blank_canvas(240, 320).shape, (240, 320, 3))
c.eq("빈칸 ②③ 블록 안의 화소는 빨강", lambda: b.pixel(b.draw_block(b.blank_canvas(240, 320), 200, 30, 50, b.RED), 210, 40), (0, 0, 255))
c.eq("빈칸 ②③ 블록 바깥은 회색 그대로", lambda: b.pixel(b.draw_block(b.blank_canvas(240, 320), 200, 30, 50, b.RED), 40, 210), (200, 200, 200))
c.eq("빈칸 ②  블록의 넓이 = 50 × 50 화소", lambda: int((b.draw_block(b.blank_canvas(240, 320), 200, 30, 50, b.RED) == b.RED).all(axis=2).sum()), 2500)
c.done()
