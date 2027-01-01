"""예제 6-B: 일부러 틀린 프로그램 — 오류 메시지를 읽고 한 곳을 고친다."""


def area(width, height):
    return width * heigth


def main():
    blocks = {"red": (50, 50), "green": (60, 40)}
    for name, (w, h) in blocks.items():
        print(name, area(w, h), "화소")


main()
