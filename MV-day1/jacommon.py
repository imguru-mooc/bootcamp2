"""MV-day1 공통 도구 — 점검 스크립트(checks/)가 함께 씁니다."""
import importlib.util
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load(name):
    """exercises/<name>.py 를 모듈로 읽는다. JA_SOL=1 이면 solutions/ 에서 읽는다 (강사용)."""
    folder = "solutions" if os.environ.get("JA_SOL") == "1" else "exercises"
    path = ROOT / folder / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class Checker:
    """한 줄에 하나씩 ✅ / ❌ 를 찍고, 끝에 합계를 알려 준다."""

    def __init__(self, title):
        self.total = 0
        self.bad = 0
        print(f"🔎 {title}")

    def eq(self, label, func, expect):
        self.total += 1
        try:
            got = func()
        except NameError as e:
            self.bad += 1
            print(f"  ❌ {label} — 아직 ____ 가 남아 있습니다 ({e})")
            return
        except NotImplementedError:
            self.bad += 1
            print(f"  ❌ {label} — 아직 구현하지 않았습니다 (raise NotImplementedError 줄을 지우고 작성)")
            return
        except Exception as e:  # noqa: BLE001 — 학생 코드의 모든 오류를 한 줄로 보여 준다
            self.bad += 1
            if "____" in str(e):
                print(f"  ❌ {label} — 아직 ____ 가 남아 있습니다")
                return
            print(f"  ❌ {label} — 실행 중 오류: {type(e).__name__}: {e}")
            return
        if got == expect:
            print(f"  ✅ {label}")
        else:
            self.bad += 1
            print(f"  ❌ {label} — 기대 {expect!r} · 실제 {got!r}")

    def done(self):
        ok = self.total - self.bad
        if self.bad == 0:
            print(f"🎉 모두 통과 ({ok}/{self.total})")
        else:
            print(f"➡️  {ok}/{self.total} 통과 — ❌ 줄을 고치고 다시 실행하세요")
        sys.exit(1 if self.bad else 0)
