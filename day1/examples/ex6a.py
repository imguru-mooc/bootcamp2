"""예제 6-A: 숫자 표로 블록 세 개가 놓인 작업대 그림을 만들어 저장한다 (카메라 없이)."""
import sys
from pathlib import Path

import cv2

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from jacommon import load   # noqa: E402

b = load("blank6")                                   # 여러분이 채운 빈칸 6
image = b.blank_canvas(360, 480)
for x, color, name in [(60, b.RED, "red"), (200, b.GREEN, "green"), (340, b.BLUE, "blue")]:
    b.draw_block(image, x, 150, 80, color)
    cv2.putText(image, name, (x, 140), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (40, 40, 40), 2)

(ROOT / "outputs").mkdir(exist_ok=True)
cv2.imwrite(str(ROOT / "outputs/ex6a.png"), image)
print("영상의 모양 (세로, 가로, 색):", image.shape)
print("(100, 200) 의 화소 B, G, R   :", b.pixel(image, 100, 200))
print("저장: outputs/ex6a.png")
