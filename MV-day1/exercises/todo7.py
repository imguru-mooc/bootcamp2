"""직접 구현 7 — 노트북 정보를 마크다운 표로 만들기 (LAPTOP.md 의 본문)."""


def info_table(info):
    """dict 를 마크다운 표 글자로 바꾼다.

    info = {"OS": "Ubuntu 22.04", "메모리": "15731 MB"} 이면 결과는 아래 네 줄 (줄마다 끝에 "\\n"):

        | 항목 | 값 |
        | --- | --- |
        | OS | Ubuntu 22.04 |
        | 메모리 | 15731 MB |
    """
    raise NotImplementedError
