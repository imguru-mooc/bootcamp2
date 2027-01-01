"""빈칸 채우기 7 — 노트북이 찍어 준 글자에서 필요한 숫자만 꺼내기."""
import re


def parse_version(text):
    """'Ubuntu 22.04.5 LTS' → '22.04'"""
    m = re.____(r"(\d+\.\d+)", text)                # ① 글 안에서 패턴 찾기
    if m is None:
        return "unknown"
    return m.group(____)                                  # ② 첫 번째 ( ) 의 번호


def parse_memory(text):
    """free -m 의 출력에서 전체 메모리 [MB] 를 정수로"""
    for line in text.splitlines():
        if line.startswith(____):                    # ③ 어느 줄인가
            return int(line.split()[1])
    return 0


def parse_disk(text):
    """'/dev/nvme0n1p5  98G  21G  73G  23% /' → 남은 용량 73"""
    return int(text.split()[____].rstrip("G"))            # ④ 몇 번째 칸인가 (0 부터 센다)


if __name__ == "__main__":
    print("버전", parse_version("Ubuntu 22.04.5 LTS"))
    print("메모리", parse_memory("        total  used  free\nMem:    15731  3120  9000\nSwap:   2047  0  2047"), "MB")
    print("남은 디스크", parse_disk("/dev/nvme0n1p5  98G  21G  73G  23% /"), "GB")
