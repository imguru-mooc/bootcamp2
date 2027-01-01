"""내 노트북이 알려 주는 글자를 '그대로' 모읍니다 (가공은 여러분의 함수가 합니다)."""
import platform
import subprocess
from pathlib import Path


def sh(command):
    """명령 한 줄을 실행해 출력 글자를 돌려준다. 실패하면 '(없음)'."""
    try:
        done = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=10,
                              env={"PATH": "/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin", "LC_ALL": "C"})
        return done.stdout.strip() or "(없음)"
    except Exception:   # noqa: BLE001
        return "(없음)"


def read(path):
    p = Path(path)
    return p.read_text(errors="ignore").strip() if p.exists() else "(없음)"


def os_name():
    """/etc/os-release 의 PRETTY_NAME (예: 'Ubuntu 22.04.5 LTS')."""
    for line in read("/etc/os-release").splitlines():
        if line.startswith("PRETTY_NAME="):
            return line.split("=", 1)[1].strip('"')
    return "(없음)"


def cpu_name():
    """/proc/cpuinfo 의 첫 'model name'."""
    for line in read("/proc/cpuinfo").splitlines():
        if line.startswith("model name"):
            return line.split(":", 1)[1].strip()
    return "(없음)"


def collect():
    """노트북이 찍어 주는 글자 여섯 가지. 아직 사람이 읽는 모양 그대로다."""
    return {
        "OS": os_name(),
        "커널": platform.release(),
        "CPU": cpu_name(),
        "Python": platform.python_version(),
        "free": sh("free -m"),        # 여러 줄 — 빈칸 7 의 parse_memory 가 읽는다
        "df": sh("df -BG / | tail -1"),   # 한 줄 — 빈칸 7 의 parse_disk 가 읽는다
    }
