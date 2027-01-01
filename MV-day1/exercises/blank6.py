"""빈칸 채우기 6 — 영상은 숫자 표다: 표의 칸을 칠해 블록 세 개를 그리기."""
import numpy as np

RED, GREEN, BLUE = (0, 0, 255), (0, 255, 0), (255, 0, 0)      # OpenCV 의 색 순서는 B, G, R


def blank_canvas(height, width):
    """회색(200) 으로 채운 height × width 컬러 영상"""
    return np.full((height, width, ____), 200, dtype=np.uint8)      # ① 한 칸에 숫자가 몇 개 (B · G · R)


def draw_block(image, x, y, size, color):
    """왼쪽 위가 (x, y) 인 정사각형 블록을 칠한다"""
    image[____:____ + size, x:x + size] = color                        # ② 먼저 세로 (줄), 그다음 가로 (칸)
    return image


def pixel(image, x, y):
    """화소 하나의 (B, G, R) 를 정수로"""
    return tuple(int(v) for v in image[____, ____])                    # ③ 순서에 주의


if __name__ == "__main__":
    im = draw_block(blank_canvas(240, 320), 40, 100, 50, RED)
    print("모양", im.shape, "· 블록 안", pixel(im, 50, 110), "· 바깥", pixel(im, 5, 5))
